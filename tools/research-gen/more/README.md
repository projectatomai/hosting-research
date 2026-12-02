# More research, one file per site

`<domain>.py` (dots become underscores, e.g. `sidestreetmakers_com.py`) defines:

```python
GROUPS = [
    ('Topic heading in plain words', [
        ('Title of the paper or page', 'Authors or publisher, venue', '2024', 'https://...', 'Two or three sentences in our own words.'),
        ...
    ]),
    ...
]
```

build.py renders these after the key sources, one heading per group. Sources already in data.py are skipped by URL.
