# SEO 深度升级说明 | traduzionigiuratemilano.com

本包以用户确认的「国际游客与商务人士紧急需求三语网站正式包」为基础，保留原始服务和团队扩展模块。

## 新增 5 个具有独立搜索需求的页面

1. `/traduzione-patente-inglese-italiano/` — 英文驾照意大利语宣誓翻译；USA、Canada、UK、Australia 等仅为可能签发英文文件的示例，实际适用规则单独核实。
2. `/traduzione-patente-cinese-italiano/` — 中文驾照意大利语宣誓翻译，解释大陆/港澳台签发差异。
3. `/guide/noleggio-auto-rifiutato-patente/` — 在意大利机场租车被拒如何处理，区分 IDP 和官方翻译。
4. `/en/car-rental-refused-italy/` — 英文真实紧急场景专题。
5. `/zh/yidali-zijia-zuche-zhengjian/` — 中文意大利自驾、机场租车、证件要求指南。

## 同步优化

- 首页及驾照/紧急需求页面单独优化 SEO 标题、描述及意图匹配。
- 现有意大利语、英语、中文服务页面补充可见的独特 FAQ、步骤和内部链接，避免仅增加隐藏 meta keywords。
- 新增唯一的 WebPage / BreadcrumbList / Organization 结构化数据；不虚构评论、评分、营业时间、实体办公地址。
- 为首页三语相互对应的语言版本设置 x-default，独立文章不添加假 hreflang 映射。
- sitemap.xml 仅列出实际可索引页面，无虚构 lastmod；robots.txt 允许抓取。
- 继承原 vercel.json 的 host 条件重定向；实际部署后需要核对 Vercel 分配域名是否与预设匹配。

## 发布前后必核对

1. GitHub 根目录包含 `public/` 和 `vercel.json`；Vercel 输出目录为 public。
2. 使用 `https://traduzionigiuratemilano.com/` 为唯一主域名；测试 `www` 和项目 `vercel.app` 的 308 跳转（包括内部路径）。
3. 逐页测试 200，随机不存在的网址测试 404，robots 和 sitemap 可浏览器访问。
4. Search Console 验证 Domain property，提交 sitemap.xml；首页及新专题测试实际网址。
5. Google 收录和排名取决于其系统，允许抓取不构成保证。发布前应由用户确认各语言专业人员、机场及城市交付点的实际承接能力。
6. 专业指南应据 ACI/意大利法规、交通部及相关车行最新官方文件审核后再修改，避免以官方翻译替代车行明确要求的 IDP。
7. 后续资讯更新只在确有事实变化时新增真实内容与真实发布日期，不虚构更新。
