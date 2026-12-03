# 未来新增各语言负责人（正式上线前请核实）

当前网站只公开已确认的负责人信息，**没有虚构合伙人、译员头像或法院官方合作关系**。

1. 与译员核实姓名、语种、真实资质/登记编号、擅长文件、是否实际承接及法院宣誓，以及是否同意将这些资料用于公开网站。
2. 将已授权头像放入 `public/assets/team/`，建议 4:5 人像 WebP/JPG，文件名只用小写英文字母与连字符。
3. 复制 `content/professionisti.json` 里已有的对象并填写各语种 `role`、`languages`、`qualification`、`specialties`，上传照片后设置 `photo` 为 `/assets/team/xxx.webp`。
4. 仅在资料确认可公开后设置 `published: true`；暂不公开可设 `false`。
5. 在项目根目录执行 `python3 scripts/update_professionisti.py`，自动更新意大利语、英语和中文的团队卡片 HTML。
6. 将更新后的内容上传 GitHub，Vercel 会重新部署。新增人员请核对个人隐私及肖像授权，并与其确认职位用词（协作译员、负责人、合伙人），不能提前使用尚未成立的 studio associato 身份。

注意：脚本只替换标注的卡片区域，不会改变网页主结构或 SEO canonical。若今后每位专业译员拥有独立个人介绍页，再另行创建独立 URL 并更新 Sitemap。
