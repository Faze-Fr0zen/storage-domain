import os
from typing import Any

from nutricare_data_packages import StorageBase


# 先设置环境变量
os.environ["mongodb_url"] = "192.168.10.56:27017"
os.environ["NUTRICARE_TICKET_ID"] = "ticket-001"
os.environ["NUTRICARE_TASK_ID"] = "task-001"


class DemoStorage(StorageBase):
    @property
    def storage_subdir(self) -> str:
        return "demo"

    def _write_impl(
        self, relative_path: str, data: bytes, **kwargs: Any
    ) -> tuple[bool, Any]:
        target, _ = self.resolve_path(relative_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        return True, None


def main():
    storage = DemoStorage()

    relative_path = "sample/hello5.txt"
    content = b"hello Xiong_Zong2"

    # 单入口写文件（自动维护元数据）
    ok = storage.write(relative_path, content)
    path, _ = storage.resolve_path(relative_path)

    print("写入成功:", ok)
    print("文件是否存在:", path.exists())
    print("文件内容:", path.read_bytes())
    print("存储根目录:", storage.get_root())

    doc = storage.metadata_collection.find_one(
        {"storage_subdir": "demo", "relative_path": relative_path}
    )
    print("元数据:", doc)


if __name__ == "__main__":
    main()