# wechat_agent skills

This folder contains lightweight wrappers intended to be registered as OpenClaw skills.

## Files
- topics.py: hot topics via HTTP API
- writer.py: markdown draft generator
- formatter.py: markdown to WeChat HTML
- images.py: image search (Pexels by default)
- publisher.py: publish or create drafts

## Environment variables
- HOT_TOPICS_API_URL
- WECHAT_MD2WECHAT_CLI
- PEXELS_API_KEY
- PEXELS_API_URL (optional)
- WECHAT_APPID
- WECHAT_SECRET

## Dependencies
- requests
- markdown (optional fallback)
- wechat-publisher (optional)
- wechatpy (optional)
