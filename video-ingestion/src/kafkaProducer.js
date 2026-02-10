const { Kafka } = require("kafkajs");

const kafka = new Kafka({
  clientId: "video-ingestion",
  brokers: ["localhost:9092"]
});

const producer = kafka.producer();

async function connectProducer() {
  await producer.connect();
  console.log("🟢 Kafka producer connected");
}

async function sendFrame(frame) {
  await producer.send({
    topic: "frames.raw",
    messages: [
      { value: JSON.stringify(frame) }
    ]
  });

  console.log("📤 Frame sent to Kafka:", frame.frame_id);
}

module.exports = { connectProducer, sendFrame };