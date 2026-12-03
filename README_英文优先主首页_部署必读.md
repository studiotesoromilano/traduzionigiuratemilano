# 英文主首页与国际客户 SEO 升级说明（2026-12-04）

## 本版确切变更
- **主域名 `/` 现在是英文主首页**。以国际游客、海外英文使用者、在意人士、律师及国际企业为客户群；既包含驾照，也包含法律/商务/个人文件。
- 原意大利语首页保留到 `/it/`，中文首页仍为 `/zh/`。
- **原 `/en/` 首页通过 Vercel 308 永久重定向到 `/`**，避免两个英文首页重复；其他 `/en/.../` 英语详情页完全保留原路径。
- 英语首页提供新的专业英文标题、真实受众场景、所需文件清单、客户常见问题、明确委托邮件入口、可核实专业资质及适用性提醒。
- 英文版顶部导航和页脚切换为英语，并改进英语内部链接；保留 Duomo、Malpensa MXP、Linate LIN、Venice VCE 和预约取件覆盖图。
- 重新核对首页 `canonical`、`hreflang`（en / it / zh / x-default）、站点地图及 robots。Sitemap 新增 `/it/`，去掉已变为重定向的 `/en/`。
- 所有其他非首页的现有 URL 均保持不变；不会修改 `traduzionegiuratacinese.com` 或 `studiotesoromilano.com`。

## 部署前尤其注意
此版本把原首页语言从意大利语改为英语，这是**SEO 定位调整，不保证 Google 排名提升**。Google 需要重新抓取网址并理解变更；原 `/en/` 的搜索信号会随着永久跳转逐步迁移。

## GitHub / Vercel 更新
1. 将这个 ZIP 解压为文件夹；**上传文件夹内的内容，而不是文件夹本身**到 `studiotesoromilano/traduzionigiuratemilano` GitHub 仓库根目录。
2. **删除 GitHub 中旧的 `public/en/index.html` 文件**（新版里故意不包含它），并增加 `public/it/index.html`；同时用新版覆盖 `public/index.html`, `public/sitemap.xml`, `vercel.json`, `public/assets/style.css` 及相应已改动英语详情页。
3. GitHub 上传可能无法自动删除旧文件。如果不删除 `public/en/index.html`，Vercel 重定向规则仍应优先处理 `/en/`，但源文件保留会造成后期维护困惑；最好在 GitHub 中单独删除旧文件。
4. 在 Vercel 部署完成并显示 Ready 后实际测试：`/` 英语 200、`/it/` 意大利语 200、`/zh/` 中文 200、`/en/` 跳转到 `/`、`/en/driving-licence-translation/` 仍 200、Sitemap 页面包含 `/it/` 但不含 `/en/`。
5. Search Console 原有 Domain 属性和 sitemap 提交记录无需删除或重新验证；再次检查新主首页与 `/it/`，Sitemap 若尚未更新“上次读取”，可重新提交同一个标准地址 `sitemap.xml`。Google 收录可能需要一段时间。
6. 所有机场交付均必须**预先确认**具体日期、地点、终端、语言及文件情况；翻译不确保租车方接受，也不能取代 IDP/驾驶证的实际法规要求。

## 本地离线检测
`python3 scripts/check_site.py`
该工具检验 HTML / Canonical / hreflang / 资源路径 / sitemap；真实部署是否响应 308、是否被 Google 收录仍须在 Vercel 和 Search Console 验证。
