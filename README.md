# GPT Image 2 黑皮书

> 一本围绕 **GPT Image 2** 的横版电子画册。它以 40 页定稿 PPT 为主体，配套 40 页完整提示词中英对照附录，记录一次从观点、视觉到提示词生成逻辑的完整创作过程。

![GPT Image 2 黑皮书封面](./banner.png)

## 在线阅读

推荐优先阅读精简版电子画册：

- [HTML 电子画册](./GPT-Image-2-黑皮书-精简版.html)
- [PDF 电子画册](./GPT-Image-2-黑皮书-精简版.pdf)
- [PPTX 版本](./GPT-Image-2-黑皮书-精简版.pptx)

精简版共 `80` 页：

- `40` 页 PPT 主视觉页
- `40` 页完整提示词中英对照附录页

## 这本书讲什么

这不是一份参数手册，也不是单纯的 AI 生图作品集。

这本黑皮书试图回答一个更具体的问题：

> 当 GPT Image 2 开始把字写对、把题做对，它会怎样改变内容行业的前期创意与视觉沟通流程？

核心内容包括：

- GPT Image 2 为什么值得单独拿出来讲
- 为什么文字准确性是生图模型的商业分水岭
- 为什么语义理解和复杂任务执行比单纯画质更重要
- 它对影视动画、展厅数字内容、企业宣传片、文博科普内容的影响
- 它在图像伪造、社交媒体截图、伪历史照片等场景中带来的风险
- 每页视觉背后的完整中英文提示词

## 核心判断

> **GPT Image 2 的最大优势，不是更会画，而是更会读题。**

更准确地说，它把过去最难同时成立的几件事放到了一起：

- 字写对
- 题做对
- 图做成
- 开始影响真实工作流

对内容公司来说，它最先改变的不是后期制作，而是前期：

- 更快出概念
- 更快做提案
- 更快建立客户共识
- 更快把复杂知识转成可视化内容

## 适合谁看

- 影视动画导演、制片、前期开发团队
- 展厅数字内容策划、创意总监、视觉提案团队
- 企业宣传片团队、品牌片创意与提案人员
- 文博、科普、知识可视化内容团队
- AI 生图、提示词工程、视觉可信度风险研究者

## 预览

### 文字能力

![文字能力页](./screenshots/text-advantage.png)

### 行业影响

![行业影响页](./screenshots/industry-impact.png)

### 风险提示

![风险页](./screenshots/risk-page.png)

## 仓库结构

```text
gpt-image-2-black-book/
├─ README.md
├─ GPT-Image-2-黑皮书-精简版.html
├─ GPT-Image-2-黑皮书-精简版.pdf
├─ GPT-Image-2-黑皮书-精简版.pptx
├─ banner.png
├─ cover.png
├─ visual-assets/
│  └─ 40 页 PPT 主视觉图
├─ appendix-pages-final/
│  └─ 40 页完整提示词中英对照附录图
├─ screenshots/
│  ├─ text-advantage.png
│  ├─ industry-impact.png
│  └─ risk-page.png
└─ src/
   ├─ build_simplified_book.py
   └─ build_magazine_book.py
```

## 文件说明

主推版本：

- `GPT-Image-2-黑皮书-精简版.html`：适合电脑全屏阅读的横版电子画册
- `GPT-Image-2-黑皮书-精简版.pdf`：适合下载、归档和转发
- `GPT-Image-2-黑皮书-精简版.pptx`：适合继续二次编辑或演示

素材目录：

- `visual-assets/`：40 页 PPT 主视觉图
- `appendix-pages-final/`：40 页最终附录页，包含完整提示词中英对照
- `screenshots/`：README 预览图

构建脚本：

- `src/build_simplified_book.py`：重新生成精简版 HTML、PDF、PPTX
- `src/build_magazine_book.py`：生成完整版电子画册，包含解构页

## 重新生成

如需在本地重新生成精简版，请运行：

```powershell
python .\src\build_simplified_book.py
```

如果你的本地 Python 环境缺少图片或 PDF 相关依赖，可以使用自带完整运行环境的方式执行。

## 参考资料

### 官方资料

- [OpenAI GPT Image 2 模型页](https://developers.openai.com/api/docs/models/gpt-image-2)
- [OpenAI Images and Vision 指南](https://developers.openai.com/api/docs/guides/images-vision)
- [OpenAI ChatGPT Images 2.0 发布页](https://openai.com/index/introducing-chatgpt-images-2-0/)

### 行业与案例参考

- [CreateVision: GPT Image 2 完全指南](https://createvision.ai/zh/guides/gpt-image-2-complete-guide)
- [APIMart: GPT Image 2 Deep Dive](https://apimart.ai/zh/blog/gpt-image-2-deep-dive)
- [AIHub: ChatGPT Images 2.0 介绍](https://www.aihub.cn/ai-model/chatgpt-images-2-0/)
- [澎湃新闻：相关报道](https://www.thepaper.cn/newsDetail_forward_32940820)
- [OpenNana Prompt Gallery](https://opennana.com/awesome-prompt-gallery?model=ChatGPT)

## 说明

本仓库定位为一个中文 AI 图像生成电子画册项目。内容基于既有技术分享 PPT 扩展整理而成，重点展示 GPT Image 2 在图文生成、复杂提示词理解、行业提案和视觉可信度风险中的作用。

本书中的图片与提示词用于学习、研究与方法展示。涉及模型能力、产品发布时间或 API 信息时，请以 OpenAI 官方文档为准。
