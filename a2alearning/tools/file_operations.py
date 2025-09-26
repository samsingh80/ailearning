"""
File Operations Tool for ADK Agents

This tool allows agents to perform file system operations.
"""

import os
import json
from typing import Dict, Any, List
from pathlib import Path

class FileOperationsTool:
    """A tool for performing file operations within ADK agents."""

    def __init__(self, base_path: str = "."):
        """Initialize the file operations tool."""
        self.name = "file_operations"
        self.description = "Perform file system operations like reading, writing, and listing files"
        self.base_path = Path(base_path).resolve()

    def get_tool_definition(self) -> Dict[str, Any]:
        """Get the tool definition for ADK integration."""
        return {
            "name": self.name,
            "description": self.description,
            "parameters": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": ["read", "write", "list", "exists", "delete"],
                        "description": "The file operation to perform"
                    },
                    "path": {
                        "type": "string",
                        "description": "The file or directory path"
                    },
                    "content": {
                        "type": "string",
                        "description": "Content to write (required for write operation)"
                    }
                },
                "required": ["operation", "path"]
            }
        }

    async def execute(self, operation: str, path: str, content: str = None) -> Dict[str, Any]:
        """Execute a file operation."""
        try:
            file_path = self.base_path / path

            if operation == "read":
                return await self._read_file(file_path)
            elif operation == "write":
                return await self._write_file(file_path, content or "")
            elif operation == "list":
                return await self._list_directory(file_path)
            elif operation == "exists":
                return await self._check_exists(file_path)
            elif operation == "delete":
                return await self._delete_file(file_path)
            else:
                return {
                    "status": "error",
                    "message": f"Unknown operation: {operation}"
                }

        except Exception as e:
            return {
                "status": "error",
                "message": f"File operation failed: {str(e)}"
            }

    async def _read_file(self, file_path: Path) -> Dict[str, Any]:
        """Read a file's content."""
        if not file_path.exists():
            return {
                "status": "error",
                "message": f"File not found: {file_path}"
            }

        try:
            content = file_path.read_text(encoding='utf-8')
            return {
                "status": "success",
                "operation": "read",
                "path": str(file_path),
                "content": content,
                "size": len(content)
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Failed to read file: {str(e)}"
            }

    async def _write_file(self, file_path: Path, content: str) -> Dict[str, Any]:
        """Write content to a file."""
        try:
            # Create parent directories if they don't exist
            file_path.parent.mkdir(parents=True, exist_ok=True)
            file_path.write_text(content, encoding='utf-8')
            return {
                "status": "success",
                "operation": "write",
                "path": str(file_path),
                "bytes_written": len(content.encode('utf-8'))
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Failed to write file: {str(e)}"
            }

    async def _list_directory(self, dir_path: Path) -> Dict[str, Any]:
        """List contents of a directory."""
        if not dir_path.exists():
            return {
                "status": "error",
                "message": f"Directory not found: {dir_path}"
            }

        if not dir_path.is_dir():
            return {
                "status": "error",
                "message": f"Path is not a directory: {dir_path}"
            }

        try:
            items = []
            for item in dir_path.iterdir():
                items.append({
                    "name": item.name,
                    "type": "directory" if item.is_dir() else "file",
                    "size": item.stat().st_size if item.is_file() else None
                })

            return {
                "status": "success",
                "operation": "list",
                "path": str(dir_path),
                "items": sorted(items, key=lambda x: (x["type"], x["name"]))
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Failed to list directory: {str(e)}"
            }

    async def _check_exists(self, file_path: Path) -> Dict[str, Any]:
        """Check if a file or directory exists."""
        exists = file_path.exists()
        item_type = None
        if exists:
            item_type = "directory" if file_path.is_dir() else "file"

        return {
            "status": "success",
            "operation": "exists",
            "path": str(file_path),
            "exists": exists,
            "type": item_type
        }

    async def _delete_file(self, file_path: Path) -> Dict[str, Any]:
        """Delete a file or directory."""
        if not file_path.exists():
            return {
                "status": "error",
                "message": f"Path not found: {file_path}"
            }

        try:
            if file_path.is_file():
                file_path.unlink()
            elif file_path.is_dir():
                file_path.rmdir()  # Only removes empty directories
            else:
                return {
                    "status": "error",
                    "message": f"Cannot delete: unknown file type"
                }

            return {
                "status": "success",
                "operation": "delete",
                "path": str(file_path)
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Failed to delete: {str(e)}"
            }

    def __str__(self) -> str:
        return f"FileOperationsTool(name={self.name}, base_path={self.base_path})"