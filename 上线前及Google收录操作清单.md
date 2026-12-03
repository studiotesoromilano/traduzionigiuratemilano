# Traduzioni Giurate Milano：上线前及 Google 收录检查

## 已修复的代码问题

1. 保留 `public/` 静态目录和 `trailingSlash: true`，不加入“所有页面都回到首页”的错误重写，以免软 404。
2. 首页及各专题使用 `https://traduzionigiuratemilano.com/` 为唯一正式域名，并采用自引用 canonical；三语相关页面有对应 hreflang。
3. `vercel.json` 针对预期的 `traduzionigiuratemilano.vercel.app` 项目域名以及 `www.traduzionigiuratemilano.com` 添加 308 永久重定向到无 www 正式域名，保留页面路径。注意：**如果 Vercel 实际生成的项目域名与预期不同，请先核对 Domains 中的真实地址，再修改 host 匹配规则。** 预览部署地址仍可能是其他 `.vercel.app` URL，不可仅凭此断定正式域名已规范化。
4. 目前基础版隐私说明网页设为 `noindex,follow` 并从 Sitemap 移除；**上线收集客户个人材料前应补齐完整的 GDPR 隐私信息**，这与 SEO 无关，但属于上线前必要合规事项。
5. 新增真实的静态 404 页面；`sitemap.xml` 只包含应索引的网页。
6. `scripts/check_site.py` 可重复检查文件链接、canonical、双向 hreflang、Sitemap、robots 和基本 Vercel 配置。

## GitHub → Vercel 正确部署

1. 将 ZIP **解压后的根目录内容**上传新 GitHub 仓库，确保顶层存在 `public/`、`vercel.json`、`scripts/`、`content/`。
2. 导入 Vercel 时框架选 **Other**；Root Directory 保持仓库根目录；Output Directory 使用 `public`（由 `vercel.json` 配置）。不要给它套 Next.js 或 SPA catch-all rewrite。
3. 在 Vercel → Domains 添加 `traduzionigiuratemilano.com` 与 `www.traduzionigiuratemilano.com`，根据 Vercel 显示的真实 DNS 值在域名供应商配置。确保主域名为唯一 primary。
4. 检查 `traduzionigiuratemilano.vercel.app` 是否跳转到正式域名；如果 Vercel 生成了其他项目别名，应将 `vercel.json` 中的 host 匹配值更新后重新部署。

## 上线后必须在真实网站做的检查（本地测试不能替代）

- 浏览器检查正式首页 `https://traduzionigiuratemilano.com/`、`/en/`、`/zh/`、`/traduzione-giurata-patente-estera/`、`/guide/`、`/professionisti/` 和 `/assets/style.css` 均可访问。
- 终端运行（没有命令行也可通过在线 HTTP header 检查器）：

```bash
curl -I https://traduzionigiuratemilano.com/
curl -I https://traduzionigiuratemilano.com/en/
curl -I https://traduzionigiuratemilano.com/sitemap.xml
curl -I https://traduzionigiuratemilano.com/robots.txt
curl -I https://traduzionigiuratemilano.vercel.app/
curl -I https://www.traduzionigiuratemilano.com/
```

预期：正式页面 HTTP 200；两个备用主机地址返回 301/308 指向正式域名；没有 404/5xx、循环、身份认证或 noindex。若默认项目别名没有按预期跳转，先检查 Vercel 当前分配的真实项目域名。

## Google Search Console

1. 新建 **Domain** 资源 `traduzionigiuratemilano.com`，通过 DNS TXT 验证。
2. 提交 `https://traduzionigiuratemilano.com/sitemap.xml` 并确认状态成功。
3. 网址检查正式首页 → 测试实际网址，确认允许抓取、抓取成功、允许索引；再检查意大利语驾照专题与 `/en/`、`/zh/`。
4. 检查 Google-selected canonical 是否逐步变成正式域名。规范网址更改需要 Google 再次抓取，不会即时生效。
5. 可以针对重要页面请求索引一次，不必每天重复提交；留意 Search Console → 索引 → 网页的具体状态。
6. 在已有官网 `studiotesoromilano.com` 上增加自然的相关服务链接，避免三个网站复制完全相同的正文。

**重要：技术上可抓取、允许索引，并不保证 Google 一定收录或获得排名。** Google 官方指出，抓取与索引可能需要几天至几周；质量、链接发现和规范网址信号仍然重要。
