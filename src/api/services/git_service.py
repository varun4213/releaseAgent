"""Git service for cloning and managing GitHub repositories."""

import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Optional, List, Tuple
import re
from urllib.parse import urlparse
import aiofiles
import asyncio

class GitService:
    """Service for handling Git operations."""

    MAX_REPO_SIZE_MB = 200  # 200MB limit as specified
    SUPPORTED_DOMAIN = "github.com"

    def __init__(self, base_temp_dir: str = "/tmp"):
        """Initialize Git service."""
        self.base_temp_dir = Path(base_temp_dir)
        self.base_temp_dir.mkdir(exist_ok=True)

    async def clone_repository(self, repo_url: str, task_id: str) -> Tuple[bool, str, Optional[Path]]:
        """Clone a GitHub repository.

        Args:
            repo_url: GitHub repository URL
            task_id: Unique task identifier for temp directory naming

        Returns:
            Tuple of (success, message, local_path)
        """
        try:
            # Validate URL
            if not self._is_valid_github_url(repo_url):
                return False, "Invalid GitHub repository URL", None

            # Create temporary directory for this task
            local_path = self.base_temp_dir / f"repo_{task_id}"

            # Remove existing directory if it exists
            if local_path.exists():
                shutil.rmtree(local_path)

            # Clone repository
            clone_cmd = [
                "git", "clone",
                "--depth", "1",  # Shallow clone for efficiency
                "--single-branch",  # Single branch to reduce size
                repo_url,
                str(local_path)
            ]

            # Run git clone with timeout
            process = await asyncio.create_subprocess_exec(
                *clone_cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )

            try:
                stdout, stderr = await asyncio.wait_for(
                    process.communicate(), timeout=300  # 5 minute timeout
                )
            except asyncio.TimeoutError:
                process.kill()
                return False, "Repository cloning timed out (>5 minutes)", None

            if process.returncode != 0:
                error_msg = stderr.decode('utf-8', errors='ignore')
                return False, f"Git clone failed: {error_msg}", None

            # Check repository size
            repo_size_mb = self._get_directory_size_mb(local_path)
            if repo_size_mb > self.MAX_REPO_SIZE_MB:
                shutil.rmtree(local_path)
                return False, f"Repository size ({repo_size_mb}MB) exceeds limit ({self.MAX_REPO_SIZE_MB}MB)", None

            return True, "Repository cloned successfully", local_path

        except Exception as e:
            # Cleanup on error
            if 'local_path' in locals() and local_path.exists():
                shutil.rmtree(local_path)
            return False, f"Error cloning repository: {str(e)}", None

    async def get_repository_info(self, repo_path: Path) -> dict:
        """Get basic information about the cloned repository.

        Args:
            repo_path: Path to cloned repository

        Returns:
            Dictionary with repository information
        """
        try:
            # Get total commit count
            total_commits = await self._run_git_command(repo_path, ["rev-list", "--count", "HEAD"])

            # Get default branch
            default_branch = await self._run_git_command(repo_path, ["rev-parse", "--abbrev-ref", "HEAD"])

            # Get latest commit info
            latest_commit = await self._run_git_command(repo_path, ["log", "-1", "--pretty=format:%H|%an|%ad|%s", "--date=iso"])

            # Get repository size
            repo_size_mb = self._get_directory_size_mb(repo_path)

            return {
                "total_commits": int(total_commits.strip()) if total_commits else 0,
                "default_branch": default_branch.strip() if default_branch else "main",
                "latest_commit": latest_commit.strip() if latest_commit else "",
                "size_mb": repo_size_mb,
                "path": str(repo_path)
            }

        except Exception as e:
            return {
                "error": str(e),
                "path": str(repo_path)
            }

    async def extract_last_commits(self, repo_path: Path, count: int = 20) -> Tuple[bool, str, Optional[List[dict]]]:
        """Extract information about the last N commits.

        Args:
            repo_path: Path to repository
            count: Number of commits to extract

        Returns:
            Tuple of (success, message, commits_data)
        """
        try:
            # Get commit hashes
            commit_hashes = await self._run_git_command(
                repo_path,
                ["log", "-n", str(count), "--pretty=format:%H", "--no-merges"]
            )

            if not commit_hashes.strip():
                return False, "No commits found", None

            commits = []
            for hash_line in commit_hashes.strip().split('\n'):
                hash_value = hash_line.strip()
                if hash_value:
                    # Get detailed info for each commit
                    commit_info = await self._get_commit_details(repo_path, hash_value)
                    if commit_info:
                        commits.append(commit_info)

            return True, f"Extracted {len(commits)} commits", commits

        except Exception as e:
            return False, f"Error extracting commits: {str(e)}", None

    async def cleanup_repository(self, repo_path: Path) -> bool:
        """Remove temporary repository directory.

        Args:
            repo_path: Path to repository to clean up

        Returns:
            Success status
        """
        try:
            if repo_path and repo_path.exists():
                shutil.rmtree(repo_path)
                return True
            return True
        except Exception as e:
            print(f"Warning: Failed to cleanup {repo_path}: {e}")
            return False

    def _is_valid_github_url(self, url: str) -> bool:
        """Validate if URL is a valid GitHub repository URL."""
        try:
            parsed = urlparse(url)
            return (
                parsed.scheme in ['https', 'http'] and
                parsed.netloc == self.SUPPORTED_DOMAIN and
                parsed.path.count('/') >= 2  # owner/repo or owner/repo/
            )
        except Exception:
            return False

    def _get_directory_size_mb(self, path: Path) -> float:
        """Get directory size in MB."""
        total_size = 0
        try:
            for dirpath, dirnames, filenames in os.walk(path):
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    try:
                        total_size += os.path.getsize(filepath)
                    except (OSError, IOError):
                        continue
        except Exception:
            return float('inf')

        return total_size / (1024 * 1024)  # Convert to MB

    async def _run_git_command(self, repo_path: Path, args: List[str]) -> str:
        """Run a git command in the repository."""
        cmd = ["git"] + args
        process = await asyncio.create_subprocess_exec(
            *cmd,
            cwd=repo_path,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        stdout, stderr = await process.communicate()

        if process.returncode != 0:
            error = stderr.decode('utf-8', errors='ignore')
            raise Exception(f"Git command failed: {' '.join(cmd)} - {error}")

        return stdout.decode('utf-8', errors='ignore')

    async def _get_commit_details(self, repo_path: Path, commit_hash: str) -> Optional[dict]:
        """Get detailed information about a specific commit."""
        try:
            # Get commit details
            commit_output = await self._run_git_command(
                repo_path,
                ["log", "-n", "1", "--pretty=format:%H|%an|%ae|%ad|%s|%b", "--date=iso", commit_hash]
            )

            if not commit_output.strip():
                return None

            parts = commit_output.split('|', 6)
            if len(parts) < 5:
                return None

            # Get files changed
            files_output = await self._run_git_command(
                repo_path,
                ["show", "--name-only", "--pretty=format:", commit_hash]
            )

            files_changed = [f.strip() for f in files_output.strip().split('\n') if f.strip()]

            return {
                "hash": parts[0].strip(),
                "author_name": parts[1].strip(),
                "author_email": parts[2].strip(),
                "date": parts[3].strip(),
                "subject": parts[4].strip(),
                "body": parts[5].strip() if len(parts) > 5 and parts[5].strip() else "",
                "files_changed": files_changed,
                "stats": await self._get_commit_stats(repo_path, commit_hash)
            }

        except Exception as e:
            print(f"Warning: Failed to get commit details for {commit_hash}: {e}")
            return None

    async def _get_commit_stats(self, repo_path: Path, commit_hash: str) -> dict:
        """Get commit statistics (additions/deletions)."""
        try:
            stats_output = await self._run_git_command(
                repo_path,
                ["show", "--stat", "--pretty=format:", commit_hash]
            )

            # Parse stats output
            lines = stats_output.strip().split('\n')
            files_changed = 0
            insertions = 0
            deletions = 0

            for line in lines:
                if line.strip() and not line.startswith('|') and 'files changed' in line:
                    parts = line.split(',')
                    for part in parts:
                        part = part.strip()
                        if 'files changed' in part:
                            files_changed = int(re.search(r'(\d+)', part).group(1)) if re.search(r'(\d+)', part) else 0
                        elif 'insertions' in part:
                            insertions = int(re.search(r'(\d+)', part).group(1)) if re.search(r'(\d+)', part) else 0
                        elif 'deletions' in part:
                            deletions = int(re.search(r'(\d+)', part).group(1)) if re.search(r'(\d+)', part) else 0

            return {
                "files_changed": files_changed,
                "insertions": insertions,
                "deletions": deletions
            }

        except Exception as e:
            return {
                "files_changed": 0,
                "insertions": 0,
                "deletions": 0,
                "error": str(e)
            }

# Global git service instance
git_service = GitService()
