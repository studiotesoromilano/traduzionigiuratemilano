# Traduzioni Giurate Milano — GitHub & Vercel 完整网站包

**网站域名：** https://traduzionigiuratemilano.com/
**所属品牌：** Studio TesoroMilano

## 网站内容

- 意大利语主页与六大专业业务页面，驾照宣誓翻译为核心
- 机场、米兰 Duomo、意大利主要城市市中心预约取件说明
- 英语主页和驾照／取件／其他文件入口；中文主页和驾照／取件／文件入口
- Guide e Aggiornamenti 资讯中心（目前含 3 篇原创常青指南）
- 专业资质：CTU Milano 1354；CCIAA Milano Monza Brianza Lodi Periti ed Esperti n. 3400
- robots.txt / sitemap.xml / canonical / hreflang / JSON-LD 基础 SEO

## 上传顺序

1. 在 GitHub **新建**独立仓库（建议 `traduzionigiuratemilano`），不要覆盖已有另外两个网站的仓库。
2. 将 **public 文件夹本身** 和根目录 `vercel.json`、本 README 一起上传仓库根目录。不要多套一层文件夹。
3. Vercel → Add New Project → Import Git Repository → 选择新的仓库。Framework Preset 选 `Other`，不用构建命令。
4. 项目部署后在 Settings → Domains 添加 `traduzionigiuratemilano.com` 和 `www.traduzionigiuratemilano.com`，根据 Vercel 页面给出的 **实际 DNS** 值修改域名注册商记录。
5. 验证 `/`、`/en/`、`/zh/`、`/traduzione-giurata-patente-estera/`、`/ritiro-documenti/`、`/guide/`、`/sitemap.xml` 正常打开。
6. 在 Vercel Domains 将非首选 www 版本设为重定向至正式域名；如果 Vercel 临时域名仍显示相同内容，再检查是否需要仅针对其 host 设置永久重定向，勿让正式域名产生循环。
7. Search Console 为新域名添加 Domain Property，DNS TXT 验证后提交 `https://traduzionigiuratemilano.com/sitemap.xml`。切勿提交 Vercel 临时域名作为主要收录目标。

## 编辑内容

纯静态 HTML：每页目录一个 index.html；全站 CSS：`public/assets/style.css`。新文章放在 `public/guide/文章slug/index.html`，并添加入口到 `public/guide/index.html`、更新 `public/sitemap.xml`。

## 发布前检查（重要）

- **意大利主要城市中心取件**：网站使用“需事先确认具体地点与档期”的表达。不要公布未经确认的地址或暗示各市都有自营柜台。
- **机场取件**：MXP / LIN / VCE 均须客户下单前确认时间、地点与终端等细节。
- **语言范围**：中文、英文到意大利语，不承诺所有语种；其他语言请先核实可否承接。
- **租车合作**：仅描述已委托驾照宣誓翻译客户可申请内部条件；并非保证最低价、升级或全险内容。
- **客户隐私**：已添加简要 Privacy 页面，但正式公开接收证件材料前务必补充符合自身实际的完整隐私政策（控制人身份、用途、保存期限等）；不要在网页嵌入第三方跟踪脚本或公开个人证件号码。
- **专业资质**：展示 CTU n.1354 和 CCIAA n.3400 及语言范围，正式发布前请核对官方登记状态。
- **关于驾照**：第 135 条仅适用于特定情形；翻译并不保证驾驶或租车资格。
- **最新行业动态**：目前文章是具有明确来源的常青指南，不冒充最新新闻。发布更新时需核查官方文件生效日期、文章发布日期、修订日期。

## 三个域名分工

- studiotesoromilano.com：工作室品牌与专业法律语言服务。
- traduzionegiuratacinese.com：中意文件翻译专项。
- traduzionigiuratemilano.com：面向来意大利的国际旅客、驾照、机场与全国城市取件、意大利个人及企业文件。

**特别说明：** Sitemap 和网站页面日期使用网站包制作日期 2026-12-03，请按正式发布日期适当调整；不应为了 SEO 虚假更新发布日期。


## 新增：国际驾照国家与语言指南（2026-12-03）

- 意大利语 `/guide/patenti-estere-paesi-lingue/`
- 英语 `/en/foreign-driving-licences-countries-languages/`
- 中文 `/zh/waiguo-jiazhao-guojia-yuyan/`
- 仅中文与英文到意大利语为当前直接承接语言；其他语言和国家不得对客户宣传自动办理。
- Art.135 驾驶法律要求与租车柜台接受要求必须分开；SIXT Italia 现行公开页面明确要求非拉丁文字驾照携带 IDP，不能承诺所有租车柜台必然认可宣誓翻译。
- 机场交付须确认具体预约取件点，不能作无条件落地即自驾保证。


## 专业译员直接协调模式（更新）
意大利语、英语、中文首页和专业资质页已加入“直接协调具备对应语言能力和可核实资质的实际译员；宣誓由承接译员本人完成；使用目的和接收机关要求须事先核实”的说明。不得将此描述为米兰法院对工作室的商业授权或合作关系，也不承诺所有国家或租车柜台无条件接受译文。


## 专业团队扩展架构（本版新增）
- 新增 `/professionisti/`、`/en/team/`、`/zh/tuandui/` 三语独立页面，现阶段仅展示已确认的负责人及其专业资质。
- 未来各语言负责人资料统一放在 `content/professionisti.json`；照片放进 `public/assets/team/`。资料授权、登记和职责核对后运行 `python3 scripts/update_professionisti.py`，即可自动刷新三语团队卡片。
- 不会在前台展示“即将加入的译员”空白头像、未授权姓名，也不会提前宣传已经注册合伙事务所。
- 团队页面有独立 canonical、互相对应的 hreflang，均已加入 sitemap.xml。


## 2026-12-03：机场租车临时拒绝取车场景补充

意大利语、英语、中文首页及驾照服务页增加“柜台因文件不足拒绝交车”的真实客户情境，并区分提前预约、到达后的加急评估和路检要求。另在意大利语租车指南同步说明。

**重要：** 道路交通法规允许的官方翻译与具体车行的 IDP 要求不完全一致。尤其 SIXT 对非拉丁字母驾照可能要求 IDP。页面不保证任何柜台接受、当天加急或所有签发地适用。参考官方来源已加至页面。
