import json, os, re, glob
from urllib.parse import quote

base = '/Users/vickhung/Desktop/easyappwebsite/articles'
os.chdir(base)

# Determine next article number
files = [f for f in os.listdir(base) if f.endswith('.html')]
nums = []
for f in files:
    m = re.match(r'^(\d+)-', f)
    if m:
        nums.append(int(m.group(1)))
next_num = max(nums) + 1
print('Next article number:', next_num)

today = '2026-11-30'

# Load all existing keywords to avoid duplicates
all_keywords = set()
for f in glob.glob('*-keyword-mapping.json'):
    try:
        with open(f) as fh:
            data = json.load(fh)
    except Exception:
        continue
    if isinstance(data, dict) and 'keywords' in data:
        for k in data['keywords']:
            all_keywords.add(str(k).strip())
    elif isinstance(data, list):
        for k in data:
            if isinstance(k, str):
                all_keywords.add(k.strip())
            elif isinstance(k, dict):
                for v in k.values():
                    if isinstance(v, str):
                        all_keywords.add(v.strip())
    elif isinstance(data, dict):
        for k in data.keys():
            all_keywords.add(str(k).strip())

# Also extract from filenames
for f in files:
    m = re.match(r'\d+-(.+?)\.html$', f)
    if m:
        all_keywords.add(m.group(1).strip())

def norm(s):
    return re.sub(r'[\s\-_：，。！？、（）【】《》「」『』]', '', s).lower()

blocked_norm = {norm(k) for k in all_keywords}
print('Blocked keyword count:', len(blocked_norm))

# 29 NEW keywords for 2026-11-30 batch (luxury/premium lifestyle + professional services themes)
new_keywords = [
    "香港珠寶首飾網站設計",
    "香港名錶維修網站設計",
    "香港手袋租賃網站設計",
    "香港古董拍賣網站設計",
    "香港鋼琴調音網站設計",
    "香港遊艇租賃網站設計",
    "香港私人飛機包機網站設計",
    "香港馬術學校網站設計",
    "香港測量師行網站設計",
    "香港海外升學顧問網站設計",
    "香港婚禮統籌網站設計",
    "香港婚紗攝影網站設計",
    "香港證婚律師網站設計",
    "香港花藝設計網站設計",
    "香港派對場地網站設計",
    "香港錄音室租用網站設計",
    "香港配音服務網站設計",
    "香港平面設計工作室網站設計",
    # backup pool
    "香港珠寶訂造網站設計",
    "香港鑽石批發網站設計",
    "香港鐘錶收藏網站設計",
    "香港古董傢俬網站設計",
    "香港字畫裱畫網站設計",
    "香港藝術品投資網站設計",
    "香港葡萄酒投資網站設計",
    "香港私人銀行服務網站設計",
    "香港家族辦公室網站設計",
    "香港信託公司網站設計",
    "香港遺囑律師網站設計",
    "香港知識產權律師網站設計",
    "香港調解中心網站設計",
    "香港仲裁服務網站設計",
    "香港盡職調查網站設計",
    "香港商業調查網站設計",
    "香港保鏢服務網站設計",
    "香港物業管理公司網站設計",
    "香港豪宅代理網站設計",
    "香港商舖租賃網站設計",
    "香港工廈出租網站設計",
    "香港共享辦公室網站設計",
    "香港商務中心網站設計",
    "香港虛擬辦公室網站設計",
]

def gen_title(kw):
    if 'CSS-' in kw or 'API' in kw or 'HTTP' in kw or 'Web' in kw:
        return f'{kw}：2026年最新前端技術完整指南'
    else:
        ind = kw.replace('香港','').replace('網站設計','').replace('網站開發','')
        return f'{kw}：2026年{ind}嘅數碼轉型完整指南'

filtered_pairs = []
for kw in new_keywords:
    if norm(kw) in blocked_norm:
        print(f'SKIP dup: {kw}')
        continue
    filtered_pairs.append((kw, gen_title(kw)))

assert len(filtered_pairs) >= 29, f"Only {len(filtered_pairs)} unique keywords"
selected_keywords = [p[0] for p in filtered_pairs[:29]]
titles = [p[1] for p in filtered_pairs[:29]]

slugs = []
for i, title in enumerate(titles):
    slug = selected_keywords[i]
    slug = re.sub(r'[：，。！？、（）【】《》「」『』]', '', slug)
    slug = re.sub(r'[\s]+', '-', slug)
    slug = re.sub(r'[^\w\u4e00-\u9fff\-]', '', slug)
    if len(slug) > 60:
        slug = slug[:60]
    slugs.append(slug)

with open('keyword-mapping.json') as f:
    mapping = json.load(f)

# Load template from yesterday's script to keep identical HTML structure
script_dir = '/Users/vickhung/Desktop/easyappwebsite'
with open(os.path.join(script_dir, 'generate_batch_2026-11-29.py'), encoding='utf-8') as fh:
    src = fh.read()
m = re.search(r"TEMPLATE = '''(.+?)'''", src, re.S)
assert m, 'TEMPLATE not found in source script'
TEMPLATE = m.group(1)

for i in range(len(selected_keywords)):
    num = next_num + i
    kw = selected_keywords[i]
    title = titles[i]
    slug = slugs[i]
    filename = f'{num}-{slug}.html'
    encoded_slug = quote(filename)
    url = f'https://www.easyappwebsite.com/articles/{encoded_slug}'
    article_date = today
    desc = f'【2026年香港網站設計】{kw} 完整指南。EasyAppWebsite 為你詳細講解{kw}，包括市場趨勢、選擇要點、技術方案、注意事項及常見問題，助你做出明智決定。'
    meta_kw = f'{kw}, 香港網站設計, 網頁設計, 網站開發, EasyAppWebsite'
    faq_q1 = f'{kw}邊間公司好？'
    faq_a1 = f'選擇{kw}公司時，應考慮其過往案例、技術能力、客戶評價、服務範圍及售後支援。EasyAppWebsite 擁有豐富經驗，已為超過100間香港企業提供專業服務，歡迎聯絡我們免費咨詢。'
    faq_q2 = f'{kw}大約幾錢？'
    faq_a2 = '價錢因應項目複雜度、功能需求及技術難度而定。基本功能約 HK$15,000-30,000，中等複雜度約 HK$30,000-80,000，大型定制項目需 HK$80,000 以上。建議先獲取詳細報價。'
    faq_q3 = f'整個{kw}流程需時幾耐？'
    faq_a3 = '一般項目需時 4-12 星期，視乎功能複雜度、內容準備情況及修改次數。簡單整合約 4-6 星期，複雜定制開發可能需 3 個月以上。'
    faq_q4 = f'{kw}有咩注意事項？'
    faq_a4 = '必須確認：技術兼容性、瀏覽器支援程度、性能影響、數據私隱合規、後續維護成本。EasyAppWebsite 提供專業評估，確保方案穩定可靠。'
    html = TEMPLATE.format(
        title=title, title_short=title[:30], desc=desc, meta_kw=meta_kw,
        article_date=article_date, url=url, kw=kw,
        faq_q1=faq_q1, faq_a1=faq_a1, faq_q2=faq_q2, faq_a2=faq_a2,
        faq_q3=faq_q3, faq_a3=faq_a3, faq_q4=faq_q4, faq_a4=faq_a4,
    )
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html)
    mapping.append(kw)
    print(f'Created: {filename}')

with open('keyword-mapping.json', 'w', encoding='utf-8') as f:
    json.dump(mapping, f, ensure_ascii=False, indent=2)

print(f'\nTotal keywords in mapping: {len(mapping)}')
print(f'Generated {len(selected_keywords)} new articles.')
