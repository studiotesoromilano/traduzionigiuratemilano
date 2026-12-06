# V3 — Legal Insights & News 首批上线版
基于 2026-12-07 SIXT 修正版。保留原始网站和部署架构，新增 6 篇三语专业指南（18页）、2组语言服务（6页）及3个知识中心目录，合计82个 index.html（81个可索引）。

## 部署
解压后将项目文件提交原 GitHub 仓库，Vercel outputDirectory 保持 public。新版 sitemap: https://traduzionigiuratemilano.com/sitemap.xml 。

## 内容维护
三语目录 /it/news-blog/、/en/insights/、/zh/insights/。每篇文章独立URL、三语 hreflang、canonical、BlogPosting 数据、官方来源与相关服务链接。首批为专业指南和2026行业议题观察，不冒充实时新闻。未虚构发布时间或人工审核记录。上线前请负责人审核并在正式发布时填写真实发布日期。content/insights.json 与 content/language-services.json 为可编辑内容备份；修改备份不会自动修改HTML，需同步更新对应 public 页面、目录、RSS 与 sitemap。三个语言 RSS 已生成。本版没有配置自动采集或自动发布/API工作流。

## 双站链接
专业网站文章已链接品牌官网及本网站的驾照翻译、机场取件等对应服务。cross-site/studiotesoromilano-backlinks.html 新增对应文章链接，需把适用片段加入另一网站原有攻略。另站源码未提供，尚未实现真实双向链接。官方引用不是官方背书或外部反链。

## 检查
python3 scripts/check_site.py 通过；JSON-LD解析通过。未真实上线、未完成浏览器视觉和交互检查，未逐个请求外链。搜索收录及AI推荐不能保证。
