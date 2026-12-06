# Traduzioni Giurate Milano — 全站功能修复与英文 SEO 审核版（2026-12-04）

## 网站定位
主域名 `https://traduzionigiuratemilano.com/` 为英文首页，面向所有能使用英文咨询的国际客户（美国、加拿大、澳大利亚、英国、香港、海外华人、阿拉伯国家客户等）。意大利语 `/it/` 和中文 `/zh/` 保留独立入口。

## 功能修复
- 修复英文首页以及 **所有英文服务页** 的 `Get a Quote / Request an Assessment / Urgent Assessment` 等按钮。点击打开同一个可键盘操作的弹窗；不会再是无响应的 `mailto:`。
- **JavaScript 禁用时**：各 CTA 链接进入 `/en/contact/`，该页面有常驻咨询表单及明确的邮箱地址。
- 两种发送方式：①在本机邮件客户端中打开 **邮件草稿** 并由客户点击发送；②复制询价内容到 Gmail、Outlook 等任何网页邮箱手动发送。**网站没有服务端邮件接口，无法自动收信**。
- 统一英文页顶部导航、咨询按钮、英语文章链接、底部 CTA；保留三语内容与之前对 CSS 的修复。
- 页面图片提供 WebP 优化版并保留旧 PNG 以避免旧缓存引用失效。

## 搜索需求与 SEO
新增 `/en/contact/`、`/en/guides/`、`/en/airport-pickup-driving-licence-translation/`、`/en/usa-canada-australia-hong-kong-driving-licence-italy/`、`/en/notary-legal-business-sworn-translations/`。
加强原有首页及驾驶证、机场取件、法律文件、紧急文书专题的**自然内部链接**。新增页面均有独立 Title、Description、Canonical、WebPage/Breadcrumb JSON-LD。不创建虚构服务地点、保证租车被接受、保证当天取件或者对未确认的其他语言保证译员。
SEO 依据：Google Search Central 的 helpful content、internal links、canonical 与 multilingual 指导；具体关键词是基于客户需求的**搜索意图假设**，不是已核实的 Google 搜索量数据。

## 直接更新 GitHub
1. 下载 ZIP **解压**，打开解压后的文件夹。
2. 将 **public / content / scripts / vercel.json** 和 README 等文件同步到 GitHub 仓库根目录，覆盖旧版本。
3. IMPORTANT: 删除 GitHub 中之前的 `public/en/index.html`（旧 `/en/` 路径必须重定向到英文主首页，不得在此保留旧 HTML）。
4. 在 Vercel 确认 Production 部署 Ready。以浏览器无痕窗口检查：`/`、`/en/contact/`、`/en/urgent-document-help/`、`/en/guides/`。
5. 点击首页和紧急帮助页面上的 Get a Quote / Request an Assessment。填写邮箱与服务，检查弹窗和复制询价；如邮件 app 未安装则在 Gmail/Outlook 粘贴发送。**不要把“草稿已生成”当作邮件已发出。**
6. Search Console 原 `sitemap.xml` 不用反复提交；更新后到 Sitemap 查看已发现网址数量变化，再使用 URL Inspection 重点检查英文首页及 3 个新服务页。Google 是否收录及排名不能保证。

## 发布后仍要实测
Vercel 对 `www` / `vercel.app` 临时域名的 308 跳转、线上实际是否有浏览器缓存、Google 选择的规范网址、真实邮件客户端启动和不同租车公司现场规定，都必须上线后单独验证。本包本地测试不能替代生产环境验收。
