# Videos

Each lecture is stored as ordinary, playable MP4 files of about 30 minutes each (GitHub refuses
files over 100 MB, so a long lecture is cut into parts). Click a file, then "View raw" or the download
button, and play it in any video player. Watch the parts in order.

| Lecture | Version | Parts (in order) | Length |
|---|---|---|---|
| Part I, Chapter 1: The big picture | 1080p preview, captions only, no voice (older script) | [part 1](PartI_Ch01_preview_part1.mp4), [part 2](PartI_Ch01_preview_part2.mp4), [part 3](PartI_Ch01_preview_part3.mp4) | 90.7 min |

The narrated 1080p version of each chapter (Voice B, university-lecture style) is added here as soon as
it is rendered, and will replace the preview.

How the parts are made (if you re-render a chapter yourself):

```
ffmpeg -i Chapter.mp4 -c copy -map 0 -f segment -segment_time 1814 -reset_timestamps 1 Chapter_part%d.mp4
```

This cuts without re-encoding, so the quality is unchanged. If a part comes out over 95 MB, lower
`-segment_time` or re-encode with a lower bitrate (`-c:v libx264 -crf 26`).
