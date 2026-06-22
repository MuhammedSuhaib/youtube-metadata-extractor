# Channel Date Scraper

A Python script that parses `channels.md` for YouTube handles and scrapes their "Joined Date" from YouTube's about page.

### Features

* Regex-based parsing of channel names and handles.
* Automated fetching of YouTube join dates.
* Rate-limiting (1s delay) to avoid IP blocks.

### Prerequisites

* Python 3.x
* `requests` library

### Usage

1. Create a `channels.md` file with the following format:
```markdown
Channel Name
@handle

```


2. Run the script:
```bash
uv run main.py
```

### Learnings

| Task | Command | Description |
| --- | --- | --- |
| **Write File** | `echo "text" > file` | Save content to file in bash |
| **Save & Exit** | `Shift + ZZ` | Write changes and quit in Vim |
| **Read File** | `cat file` | Display file contents |
| **Show Path** | `pwd` | Show current directory |
| **Go to Top** | `gg` | Jump to first line |
| **Go to Bottom** | `G` | Jump to last line |
| **Visual Line** | `V` | Enter Visual Line mode |
| **Select All** | `ggVG` | Jump to start and select all |
| **Delete All** | `ggdG` | Jump to start and delete all |