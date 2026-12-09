# Chapter 14: Multimodal AI Agents
# Section: PydanticAI's Multimodal Input Types
# Language: python  |  source.md line 5347
from pydantic_ai.messages import ImageUrl, AudioUrl, VideoUrl, DocumentUrl, BinaryContent

# URL-based inputs
image = ImageUrl(url='https://example.com/photo.jpg')
audio = AudioUrl(url='https://example.com/recording.mp3')
video = VideoUrl(url='https://example.com/video.mp4')
document = DocumentUrl(url='https://example.com/report.pdf')

# Binary content (for locally stored files)
binary_image = BinaryContent(data=b'...', media_type='image/png')
