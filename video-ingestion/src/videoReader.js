const ffmpeg = require("fluent-ffmpeg");
const ffmpegPath = require("ffmpeg-static");
const fs = require("fs");
const path = require("path");

ffmpeg.setFfmpegPath(ffmpegPath);

const FRAME_DIR = path.join(__dirname, "../frames");

function startVideoStream(videoPath, onFrame) {
  if (!fs.existsSync(FRAME_DIR)) {
    fs.mkdirSync(FRAME_DIR);
  }

  ffmpeg()
    .input(videoPath)
    .inputOptions([
    //   "-stream_loop -1"   // ✅ INPUT option
    ])
    .outputOptions([
      "-vf fps=1"
    ])
    .output(path.join(FRAME_DIR, "frame_%06d.png"))
    .on("start", () => {
      console.log("▶ FFmpeg extracting frames to disk (looping)");
    })
    .on("error", (err) => {
      console.error("❌ FFmpeg error:", err.message);
    })
    .run();

  fs.watch(FRAME_DIR, (event, filename) => {
    if (event === "rename" && filename?.endsWith(".png")) {
      const filePath = path.join(FRAME_DIR, filename);
      fs.readFile(filePath, (err, data) => {
        if (!err) {
          onFrame(data);
          fs.unlink(filePath, () => {});
        }
      });
    }
  });
}

module.exports = { startVideoStream };