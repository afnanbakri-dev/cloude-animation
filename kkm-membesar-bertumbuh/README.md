# Membesar vs Bertumbuh (promo KKM)
2D flat vector, 1080x1920, 30fps, 58s. Canvas animation (anim.js), rendered frame by frame with Playwright + ffmpeg.
Silent AAC track included so VO/music can be laid in an editor.

    node render.js stills /tmp/st 1 14 25.6      # test stills (seconds)
    node render.js video out.mp4 4               # full render, 4 workers (~2 min)
