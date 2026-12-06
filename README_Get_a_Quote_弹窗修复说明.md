# 英文首页 Get a Quote 弹窗修复说明（2026-12-04）

## 原因
旧版英文首页的 “Get a quote” 实际使用 `mailto:` 链接。没有设置默认邮件应用的电脑或浏览器点击后，可能没有任何反应；原代码未实现弹窗。

## 本次修复
- 英文主首页 `public/index.html` 的5个询价/文件审核 CTA 改成真正的英文弹窗。
- 新增 `public/assets/quote-modal.js`、在 `public/assets/style.css` 增加弹窗及移动端样式。
- 可以填写姓名、邮箱、文件类型、签发国和语言、所需日期、取件地点及用途；单击 `Open email app` 生成带完整内容的邮件草稿。
- 如果客户端没有默认邮件软件，使用 `Copy enquiry details` 复制整段询问，贴进任何网页邮箱手动发送至 studiotesoromilano@gmail.com。
- 会显示完整询价文字以便手动复制；提供单独复制邮箱地址按钮。
- 未接入第三方表单接收服务器；不会自动发送邮件。客户需要在邮箱中按 Send，并自行附加需要的扫描件。
- 保留原网站英文优先架构、三语页面、SEO 配置、图片、Vercel 配置与 Sitemap。

## 更新 GitHub
建议将整个本压缩包上传/同步到原 `traduzionigiuratemilano` GitHub 仓库根目录，按同名路径替换文件，并保持之前为英文主首页删除的旧 `public/en/index.html` 不再出现。
若已经完整部署上一版英文首页，也可以**只替换这三个文件**：
1. `public/index.html`
2. `public/assets/style.css`
3. `public/assets/quote-modal.js`（新增）

提交后 Vercel 自动部署。按 Ctrl+Shift+R 刷新，再测试 Get a quote → 填写 → Copy enquiry details / Open email app。
