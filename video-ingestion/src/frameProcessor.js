const { v4: uuidv4 } = require("uuid");

function processFrame(buffer) {
  return {
    frame_id: uuidv4(),
    timestamp: new Date().toISOString(),
    camera_id: "CAM_001",
    frame: buffer.toString("base64")
  };
}

module.exports = { processFrame };