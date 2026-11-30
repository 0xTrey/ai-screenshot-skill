from pathlib import Path


ROOT = Path(__file__).parents[1]


def test_count_is_validated_before_shell_use():
    for name in ("screenshots.md", "ss.md"):
        text = (ROOT / "claude-commands" / name).read_text()
        assert "from 1 through 20" in text
        assert "Never place the raw argument in Bash source" in text
        assert "head -n 1" in text
        assert "head -n {count}" not in text
        for command in text.split("`"):
            if command.startswith("ls -t "):
                assert "$ARGUMENTS" not in command
                assert "${ARGUMENTS" not in command
                assert "{count}" not in command
