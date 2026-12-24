import re
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
README_PATH = REPOSITORY_ROOT / "README.md"
LOCAL_ASSET_PATTERN = re.compile(
    r"""(?:src|srcset)\s*=\s*["']([^"']+)["']|!\[[^\]]*\]\(([^)]+)\)""",
    re.IGNORECASE,
)


class ReadmeAssetTests(unittest.TestCase):
    def test_local_image_references_resolve_to_repository_files(self):
        readme = README_PATH.read_text(encoding="utf-8")
        references = []

        for match in LOCAL_ASSET_PATTERN.finditer(readme):
            for value in match.groups():
                if value is None:
                    continue
                references.extend(
                    path.strip()
                    for path in value.split(",")
                    if path.strip().startswith("./")
                )

        self.assertTrue(references, "Expected README to contain local image references")
        missing = sorted(
            {
                reference
                for reference in references
                if not (REPOSITORY_ROOT / reference).is_file()
            }
        )
        self.assertFalse(missing, f"README references missing local assets: {missing}")


if __name__ == "__main__":
    unittest.main()
