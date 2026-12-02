GROUPS = [
    ("Finding the moment worth clipping", [
        ("QVHighlights: detecting moments and highlights in videos via natural language queries", "Lei, Berg and Bansal, NeurIPS (arXiv)", "2021", "https://arxiv.org/abs/2107.09609",
         "The authors built a large set of videos where people marked the moments matching a written description and rated how much each part stood out. It made it possible to train and test tools that jump straight to the part you describe, though they still miss on unusual requests."),
        ("Bridging the gap: a unified video comprehension framework for moment retrieval and highlight detection", "arXiv preprint (CVPR)", "2024", "https://arxiv.org/abs/2311.16464",
         "This work treats finding a described moment and picking out highlights as closely related jobs and handles both in one model, improving on earlier results on public benchmarks. Suggesting clip start and end points automatically is getting more reliable, but a person should still make the final call."),
        ("Video summarization using deep neural networks: a survey", "Apostolidis et al., Proceedings of the IEEE (arXiv)", "2021", "https://arxiv.org/abs/2101.06072",
         "A broad review of methods that shorten long videos to their key parts. The authors note that judging what counts as important is partly a matter of taste, and that benchmarks are small, so automatic picks work best as suggestions."),
        ("Video summarization techniques: a comprehensive review", "arXiv preprint", "2024", "https://arxiv.org/abs/2410.04449",
         "A more recent review covering both classic and newer AI-based ways to condense video, along with their trade-offs in speed and accuracy. Useful background for choosing a light method that can run on a person's own device."),
    ]),
    ("Captions and accessible clips", [
        ("Understanding success criterion 1.2.2: captions (prerecorded)", "W3C Web Accessibility Initiative", "", "https://www.w3.org/WAI/WCAG21/Understanding/captions-prerecorded.html",
         "The web accessibility standard explains why recorded video with sound needs captions, and that captions should include important sounds as well as speech. Making captions easy to add helps any shared clip reach deaf and hard-of-hearing viewers."),
        ("Vocabulary acquisition through viewing captioned and subtitled video: a scoping review and meta-analysis", "Systems (MDPI)", "2022", "https://mdpi.com/2079-8954/10/5/133",
         "Pooling studies of language learners, this review found that watching video with captions helped people pick up new words more than watching without them. Captions add value well beyond access needs."),
        ("Learning from text, video, or subtitles: a comparative analysis", "Tarchi, Zaccoletti and Mason, Computers and Education", "2021", "https://flore.unifi.it/bitstream/2158/1206797/2/Tarchi%202021%20Learning%20from%20media.pdf",
         "Students learned similar amounts from reading a text, watching a video or watching with subtitles, with some differences by type of understanding tested. Format alone does not decide learning, but captions did not get in the way."),
    ]),
    ("Short clips and attention", [
        ("Short-form videos degrade our capacity to retain intentions: effect of context switching on prospective memory", "Chiossi et al., ACM CHI (arXiv)", "2023", "https://arxiv.org/abs/2302.03714",
         "In a lab study, rapidly switching between many short videos made it harder for people to remember to do something they had planned, compared with other activities. The effect came from constant switching, which argues for tools that make a single good clip rather than an endless feed."),
    ]),
    ("Cutting and sharing video cleanly", [
        ("Seeking", "FFmpeg project wiki", "", "https://trac.ffmpeg.org/wiki/Seeking",
         "The open-source video toolkit explains why cutting without re-encoding can only start at certain keyframes, while frame-accurate cuts need re-encoding. Knowing this trade-off lets a clip tool offer both fast cuts and exact ones."),
        ("Web video codec guide", "MDN Web Docs (Mozilla)", "", "https://developer.mozilla.org/docs/Web/Media/Formats/Video_codecs",
         "A practical guide to which video formats browsers can play, with notes on quality, file size and licensing for each. It helps pick output settings that will play almost anywhere a clip is shared."),
        ("WebCodecs", "World Wide Web Consortium", "2026", "https://www.w3.org/TR/webcodecs/",
         "This web standard gives pages direct access to the browser's video encoders and decoders. It makes it possible to trim and re-encode clips on the viewer's own device, so the video never has to be uploaded."),
    ]),
    ("Privacy and provenance", [
        ("Geolocation information in mobile video files", "Pipe (addpipe.com) technical write-up", "", "https://blog.addpipe.com/geolocation-metadata-ios-android-video-files/",
         "This technical write-up shows that videos recorded on phones can carry the place they were filmed inside the file. A clip tool should strip that hidden location by default so sharing a moment does not share where you live."),
        ("C2PA technical specification", "Coalition for Content Provenance and Authenticity", "", "https://c2pa.org/specifications/specifications/1.3/specs/C2PA_Specification.html",
         "An open standard for attaching a signed record of where a piece of media came from and how it was edited. It is optional and still spreading, but it offers a way for creators to show a clip is genuinely theirs."),
    ]),
]
