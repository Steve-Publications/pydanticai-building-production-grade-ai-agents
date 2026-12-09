# Chapter 16: Real-Time Voice Conversations with PydanticAI
# Section: Real-Time Deployment Patterns
# Language: javascript  |  source.md line 6586
const rtc = new RTCPeerConnection();
const offer = await rtc.createOffer();
await rtc.setLocalDescription(offer);

const res = await fetch('/api/realtime/signaling?sdp_offer=' + encodeURIComponent(offer.sdp), {
    method: 'POST',
});
const { sdp } = await res.json();
await rtc.setRemoteDescription({ type: 'answer', sdp });
