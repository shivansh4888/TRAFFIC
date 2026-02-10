require("dotenv").config();
const { startVideoStream } = require("./videoReader");
const { processFrame } = require("./frameProcessor");
const { connectProducer, sendFrame } = require("./kafkaProducer");

(async () => {
  try {
    await connectProducer();   // 🔴 THIS WAS MISSING / NOT RUNNING

    console.log("🎥 Video ingestion started (Kafka connected)");

    startVideoStream(process.env.VIDEO_PATH, async (data) => {
        try {
          if (!data || !Buffer.isBuffer(data)) {
            return; // 🔒 ignore invalid frames
          }
      
          const frame = processFrame(data);
          await sendFrame(frame);
      
          console.log("📤 Frame sent to Kafka:", frame.frame_id);
        } catch (err) {
          console.error("❌ Frame processing error:", err.message);
        }
      });

  } catch (err) {
    console.error("❌ Kafka connection failed:", err.message);
  }
})();