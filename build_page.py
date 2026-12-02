# Let's check if we need to regenerate or patch index_4.html so that any missing image (like 1f-1j)
# removes its thumbnail slot (.g-thumb) or hides its container cleanly instead of showing blank/text boxes.
import json

products = [
  {"id": 1, "folder": "blue_label_1", "name": "休闲迷你托特包 Casual Mini Tote", "price": 249.0, "before": 655.26, "saved": 406.26, "pct_off": 62, "zhe": 3.8, "variants": "深蓝色 Navy", "intro": "小巧百搭的日常通勤迷你托特包，入门入手零负担！"},
  {"id": 2, "folder": "blue_label_1", "name": "局部格纹尼龙迷你单肩斜挎包 Partial Crestbridge Check Nylon Mini Shoulder", "price": 319.0, "before": 725.0, "saved": 406.0, "pct_off": 56, "zhe": 4.4, "variants": "粉色 Pink", "intro": "轻便尼龙搭配经典格纹点缀，甜美又实用的斜挎小包。"},
  {"id": 3, "folder": "blue_label_1", "name": "格纹PVC护照夹 Crestbridge Check PVC Passport Case", "price": 328.0, "before": 655.0, "saved": 327.0, "pct_off": 50, "zhe": 5.0, "variants": "米色B Beige B", "intro": "防刮好打理的格纹 PVC 护照夹，出境旅行或日常收纳超体面。"},
  {"id": 4, "folder": "blue_label_2", "name": "绳结手柄帆布托特包 Rope Handle Tote", "price": 385.0, "before": 770.0, "saved": 385.0, "pct_off": 50, "zhe": 5.0, "variants": "象牙白 Ecru、深蓝条纹A Navy A、深蓝色 Navy", "intro": "特色绳结手柄设计自带度假感，三款有货颜色任挑还直接对半砍！"},
  {"id": 5, "folder": "blue_label_2", "name": "Logo刺绣草编托特包 Logo Embroidery Paper Tote", "price": 425.0, "before": 1065.0, "saved": 640.0, "pct_off": 60, "zhe": 4.0, "variants": "象牙白 Ecru", "intro": "精致 Logo 刺绣结合清爽草编质感，原价破千现在四折拿下超划算。"},
  {"id": 6, "folder": "blue_label_2", "name": "【限定】局部格纹尼龙单肩包 Partial Crestbridge Check Nylon One Shoulder", "price": 439.0, "before": 1045.24, "saved": 606.24, "pct_off": 58, "zhe": 4.2, "variants": "黑色 Black、深蓝色2 Navy 2", "intro": "限定款尼龙单肩包容量充裕又轻盈，立省六百多马币非常值得冲。"},
  {"id": 7, "folder": "blue_label_3", "name": "局部格纹PVC迷你单肩斜挎包 Partial Crestbridge Check PVC Mini Shoulder", "price": 418.0, "before": 1019.51, "saved": 601.51, "pct_off": 59, "zhe": 4.1, "variants": "黑色 Black", "intro": "防泼水 PVC 材质配经典格纹细节，原价千元出头现仅四百出头！"},
  {"id": 8, "folder": "blue_label_3", "name": "附爱心吊饰迷你托特包 Mini Tote with Heart Charm", "price": 408.0, "before": 850.0, "saved": 442.0, "pct_off": 52, "zhe": 4.8, "variants": "粉色 Pink、浅蓝色 Sax Blue", "intro": "可爱爱心吊饰加持的迷你托特包，粉嫩与浅蓝双色可选，少女心爆棚。"},
  {"id": 9, "folder": "blue_label_3", "name": "格纹Logo印花竖款单肩斜挎包 Crestbridge Check Logo Print Vertical Shoulder", "price": 485.0, "before": 1215.0, "saved": 730.0, "pct_off": 60, "zhe": 4.0, "variants": "米色B Beige B", "intro": "竖款版型利落有型，格纹与 Logo 印花辨识度高，直接狂省 RM730！"},
  {"id": 10, "folder": "blue_label_4", "name": "Logo印花迷你单肩斜挎包 Logo Print Mini Shoulder", "price": 428.0, "before": 930.43, "saved": 502.43, "pct_off": 54, "zhe": 4.6, "variants": "白色 White、黑色 Black", "intro": "简洁耐看的迷你斜挎包，黑白经典色系好搭衣服，折扣后半价不到。"},
  {"id": 11, "folder": "blue_label_4", "name": "Logo印花孔眼托特包中号 Logo Print Eyelet Middle Tote", "price": 449.0, "before": 1215.0, "saved": 766.0, "pct_off": 63, "zhe": 3.7, "variants": "深蓝色 Navy", "intro": "全场超低折扣之一，中号容量实用能装，比原价足足便宜了 RM766！"},
  {"id": 12, "folder": "blue_label_4", "name": "丝巾迷你水桶包 Scarf Mini Bucket Bag", "price": 438.0, "before": 875.0, "saved": 437.0, "pct_off": 50, "zhe": 5.0, "variants": "黑色 Black、深蓝A Navy A", "intro": "融入丝巾元素的迷你水桶包优雅别致，现享五折优惠，气质瞬间拉满。"},
  {"id": 13, "folder": "blue_label_5", "name": "格纹PVC托特包 Crestbridge Check PVC Tote", "price": 528.0, "before": 1355.0, "saved": 827.0, "pct_off": 61, "zhe": 3.9, "variants": "红色 Red、米色 Beige", "intro": "折扣力度超惊人的大牌感托特包，单件直降 RM827，买到就是赚到！"},
  {"id": 14, "folder": "blue_label_5", "name": "贝壳手提斜挎包 Bugatti Bag", "price": 479.0, "before": 1115.0, "saved": 636.0, "pct_off": 57, "zhe": 4.3, "variants": "黑色 Black", "intro": "经典贝壳包型优雅挺括，可手提可斜挎，原价过千现四百多就能带走。"},
  {"id": 15, "folder": "blue_label_5", "name": "格纹帆布方形迷你托特包 Crestbridge Check Canvas Square Mini Tote", "price": 488.0, "before": 1025.0, "saved": 537.0, "pct_off": 52, "zhe": 4.8, "variants": "红色 Red", "intro": "立体方正的迷你托特包配亮眼红色格纹，精致小巧又吸睛。"},
  {"id": 16, "folder": "blue_label_6", "name": "格纹PVC长款拉链钱包 Crestbridge Check PVC Long Wallet", "price": 475.0, "before": 950.0, "saved": 475.0, "pct_off": 50, "zhe": 5.0, "variants": "红色 Red、米色B Beige B、粉色 Pink", "intro": "钞票卡片分类齐全的长款拉链钱包，三色现货且直接五折超好入手。"},
  {"id": 17, "folder": "blue_label_6", "name": "丝巾方形迷你托特包 Scarf Square Mini Tote", "price": 518.0, "before": 865.0, "saved": 347.0, "pct_off": 40, "zhe": 6.0, "variants": "黑色 Black、深蓝A Navy A", "intro": "丝巾点缀增添日系温柔气质，方正小包型适合日常出街。"},
  {"id": 18, "folder": "blue_label_6", "name": "格纹竹节棉混纺托特包 Crestbridge Check Slub Pripera Tote", "price": 518.0, "before": 1155.0, "saved": 637.0, "pct_off": 55, "zhe": 4.5, "variants": "黄色 Yellow", "intro": "竹节棉混纺纹理自然独特，明亮黄色活力十足，直省六百多马币！"},
  {"id": 19, "folder": "blue_label_7", "name": "【限定】格纹帆布托特包 Crestbridge Check Canvas Tote", "price": 628.0, "before": 985.0, "saved": 357.0, "pct_off": 36, "zhe": 6.4, "variants": "红色 Red、紫色2 Purple 2、米色2 Beige 2", "intro": "限定款帆布托特包拥有红、紫、米三款有货色，大容量适合日常与出行。"},
  {"id": 20, "folder": "blue_label_7", "name": "格纹帆布翻盖单肩斜挎包 Crestbridge Check Canvas Flap Shoulder", "price": 558.0, "before": 1115.0, "saved": 557.0, "pct_off": 50, "zhe": 5.0, "variants": "红色 Red、米色B Beige B", "intro": "经典翻盖斜挎设计安全感满满，正好半价入手，性价比相当高。"},
  {"id": 21, "folder": "blue_label_7", "name": "【WEB限定】格纹PVC蝴蝶结迷你钱包 Crestbridge Check PVC Ribbon Mini Wallet", "price": 528.0, "before": 894.91, "saved": 366.91, "pct_off": 41, "zhe": 5.9, "variants": "粉色 Pink、红色 Red", "intro": "网店限定款加上甜美蝴蝶结细节，小包控必备的精致迷你钱包。"},
  {"id": 22, "folder": "blue_label_8", "name": "牛仔迷你托特包 Denim Mini Tote", "price": 555.0, "before": 1215.0, "saved": 660.0, "pct_off": 54, "zhe": 4.6, "variants": "黑色 Black、深蓝色 Navy", "intro": "帅气百搭的牛仔迷你托特包，现享约 46 折优惠，狂省 RM660。"},
  {"id": 23, "folder": "blue_label_8", "name": "Logo印花孔眼托特包中号 Logo Print Eyelet Middle Tote", "price": 568.0, "before": 1135.0, "saved": 567.0, "pct_off": 50, "zhe": 5.0, "variants": "白色 White、黑色 Black", "intro": "孔眼与 Logo 印花设计时尚抢眼，黑白两色有货，直接半价优惠！"},
  {"id": 24, "folder": "blue_label_8", "name": "【限定】格纹PVC对折短款钱包 Crestbridge Check PVC Bi-fold Wallet", "price": 558.0, "before": 865.0, "saved": 307.0, "pct_off": 35, "zhe": 6.5, "variants": "红色 Red、浅蓝2 Sax Blue 2、米色2 Beige 2", "intro": "限定版对折短夹小巧不占空间，三色现货可选，轻松省下三百多马币。"},
  {"id": 25, "folder": "blue_label_9", "name": "【限定】格纹PVC迷你单肩斜挎包 Crestbridge Check PVC Mini Shoulder", "price": 568.0, "before": 805.0, "saved": 237.0, "pct_off": 29, "zhe": 7.1, "variants": "红色 Red、浅蓝2 Sax Blue 2、米色2 Beige 2", "intro": "限定款迷你斜挎包配三款热门色，日常背出门轻巧又亮眼。"},
  {"id": 26, "folder": "blue_label_9", "name": "格纹帆布孔眼托特包 Crestbridge Check Canvas Eyelet Tote", "price": 685.0, "before": 1375.0, "saved": 690.0, "pct_off": 50, "zhe": 5.0, "variants": "米色B Beige B", "intro": "大容量帆布孔眼托特包原价 RM1,375，现直接半价立省 RM690！"},
  {"id": 27, "folder": "blue_label_9", "name": "【限定】格纹PVC长款拉链钱包 Crestbridge Check PVC Long Wallet", "price": 588.0, "before": 920.0, "saved": 332.0, "pct_off": 36, "zhe": 6.4, "variants": "红色 Red、浅蓝2 Sax Blue 2、米色2 Beige 2", "intro": "限定款长夹兼具实用卡位与经典格纹，三色有货，现省 RM332。"},
  {"id": 28, "folder": "blue_label_10", "name": "Logo印花孔眼托特包 Logo Print Eyelet Tote", "price": 678.0, "before": 1359.0, "saved": 681.0, "pct_off": 50, "zhe": 5.0, "variants": "深蓝A Navy A", "intro": "大气实用的 Logo 印花孔眼托特包，直接五折砍半，狂省 RM681！"},
  {"id": 29, "folder": "blue_label_10", "name": "格纹PVC对折短款钱包 Crestbridge Check PVC Bi-fold Wallet", "price": 699.0, "before": 825.0, "saved": 126.0, "pct_off": 15, "zhe": 8.5, "variants": "红色 Red、米色B Beige B、粉色 Pink", "intro": "经典格纹短款钱包涵盖红、米、粉三色，现买也能立省 RM126。"},
  {"id": 30, "folder": "blue_label_10", "name": "【限定】格纹PVC长款拉链钱包 Crestbridge Check PVC Long Wallet", "price": 728.0, "before": 887.8, "saved": 159.8, "pct_off": 18, "zhe": 8.2, "variants": "红色 Red、米色2 Beige 2、绿色1 Green 1", "intro": "限定款长夹配有少见的绿色现货及红、米色，入手立省近 RM160。"}
]

letters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j"]
for p in products:
    p["images"] = [f"{p['folder']}/{p['id']}{ch}.png" for ch in letters]
    p["category"] = "Blue Label Black Friday Sale"

html_code = f"""<!DOCTYPE html>
<html lang="zh-Hans">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>Neko Haul 日本代购 · Blue Label Black Friday Sale</title>
  <style>
    :root {{
      --bg-night: #090d1a;
      --bg-card: #11182d;
      --surface-light: #fcfaf5;
      --surface-warm: #f6f1e7;
      --gold: #f5c869;
      --crimson: #e03c4e;
      --text-light: #f8fafc;
      --text-muted: #94a3b8;
      --text-dark: #141b2d;
      --text-dark-muted: #5b6478;
      --border-gold: rgba(245, 200, 105, 0.28);
      --shadow: 0 10px 28px rgba(0, 0, 0, 0.28);
    }}

    * {{
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
    }}

    body {{
      margin: 0;
      padding: 0 0 92px 0;
      font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Noto Sans SC", "Microsoft YaHei", sans-serif;
      background: radial-gradient(circle at top center, #162347 0%, var(--bg-night) 58%);
      color: var(--text-light);
      min-height: 100vh;
    }}

    .hero {{
      position: relative;
      padding: 20px 16px 18px;
      background: linear-gradient(155deg, rgba(25, 39, 78, 0.95) 0%, rgba(10, 15, 31, 0.98) 70%);
      border-bottom: 1px solid var(--border-gold);
      overflow: hidden;
    }}

    .hero::before {{
      content: "";
      position: absolute;
      right: -30px;
      top: -30px;
      width: 170px;
      height: 170px;
      background: radial-gradient(circle, rgba(245, 200, 105, 0.22) 0%, rgba(245, 200, 105, 0) 70%);
      pointer-events: none;
    }}

    .hero-top {{
      display: flex;
      align-items: center;
      gap: 12px;
    }}

    .cat-badge {{
      width: 54px;
      height: 54px;
      border-radius: 16px;
      background: linear-gradient(135deg, #1b284d, #0b1021);
      border: 1.5px solid var(--gold);
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      box-shadow: 0 4px 14px rgba(245, 200, 105, 0.22);
    }}

    .brand-meta {{
      flex: 1;
      min-width: 0;
    }}

    .brand-tag {{
      display: inline-block;
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.4px;
      color: var(--bg-night);
      background: linear-gradient(90deg, var(--gold), #ffe099);
      padding: 2px 8px;
      border-radius: 999px;
      margin-bottom: 4px;
    }}

    .brand-title {{
      margin: 0;
      font-size: 18px;
      font-weight: 800;
      line-height: 1.25;
      color: #ffffff;
    }}

    .brand-sub {{
      margin: 2px 0 0;
      font-size: 12px;
      color: #cbd5e1;
    }}

    .sale-banner {{
      margin-top: 14px;
      padding: 11px 13px;
      border-radius: 14px;
      background: linear-gradient(90deg, rgba(224, 60, 78, 0.2), rgba(245, 200, 105, 0.16));
      border: 1px solid rgba(245, 200, 105, 0.35);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }}

    .sale-banner-text {{
      font-size: 12.5px;
      line-height: 1.45;
      color: #fef3c7;
    }}

    .sale-banner-text strong {{
      color: var(--gold);
      font-size: 13.5px;
    }}

    .sale-pill {{
      background: var(--crimson);
      color: #fff;
      font-size: 11px;
      font-weight: 800;
      padding: 5px 9px;
      border-radius: 10px;
      white-space: nowrap;
      box-shadow: 0 3px 10px rgba(224, 60, 78, 0.4);
    }}

    .toolbar {{
      position: sticky;
      top: 0;
      z-index: 20;
      background: rgba(9, 13, 26, 0.92);
      backdrop-filter: blur(12px);
      padding: 10px 14px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    }}

    .toolbar-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      flex-wrap: wrap;
    }}

    .filter-chips {{
      display: flex;
      gap: 6px;
      overflow-x: auto;
      scrollbar-width: none;
      padding-bottom: 2px;
      flex: 1;
    }}

    .filter-chips::-webkit-scrollbar {{
      display: none;
    }}

    .chip {{
      border: 1px solid rgba(245, 200, 105, 0.28);
      background: var(--bg-card);
      color: #e2e8f0;
      font-size: 12px;
      font-weight: 600;
      padding: 5px 10px;
      border-radius: 999px;
      white-space: nowrap;
      cursor: pointer;
      transition: all 0.18s ease;
    }}

    .chip.active {{
      background: var(--gold);
      color: var(--bg-night);
      border-color: var(--gold);
      font-weight: 800;
    }}

    .view-toggle {{
      display: inline-flex;
      background: var(--bg-card);
      border: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: 10px;
      padding: 2px;
      flex-shrink: 0;
    }}

    .view-btn {{
      border: none;
      background: transparent;
      color: var(--text-muted);
      font-size: 11.5px;
      font-weight: 700;
      padding: 5px 8px;
      border-radius: 8px;
      cursor: pointer;
    }}

    .view-btn.active {{
      background: var(--gold);
      color: var(--bg-night);
    }}

    .sub-bar {{
      margin-top: 8px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 11.5px;
      color: var(--text-muted);
    }}

    .sort-select {{
      background: var(--bg-card);
      color: var(--gold);
      border: 1px solid rgba(245, 200, 105, 0.3);
      border-radius: 8px;
      padding: 3px 8px;
      font-size: 11.5px;
      font-weight: 600;
      outline: none;
    }}

    .grid {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
      padding: 12px 14px;
    }}

    .grid.cols-3 {{
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 8px;
      padding: 10px 10px;
    }}

    .card {{
      background: var(--surface-light);
      color: var(--text-dark);
      border-radius: 16px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      box-shadow: var(--shadow);
      border: 1px solid rgba(245, 200, 105, 0.25);
      transition: transform 0.16s ease;
    }}

    .card:active {{
      transform: scale(0.985);
    }}

    .card-thumb {{
      position: relative;
      background: linear-gradient(135deg, #eef2ff 0%, #fef3c7 100%);
      height: 150px;
      display: flex;
      align-items: center;
      justify-content: center;
      overflow: hidden;
      cursor: pointer;
    }}

    .cols-3 .card-thumb {{
      height: 105px;
    }}

    .card-thumb img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }}

    .thumb-overlay {{
      position: absolute;
      inset: 0;
      padding: 8px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      pointer-events: none;
      background: linear-gradient(to top, rgba(9, 13, 26, 0.65) 0%, rgba(9, 13, 26, 0) 48%);
    }}

    .discount-badge {{
      display: inline-flex;
      align-items: center;
      gap: 3px;
      background: var(--crimson);
      color: #ffffff;
      font-size: 10.5px;
      font-weight: 800;
      padding: 3px 7px;
      border-radius: 8px;
      align-self: flex-start;
      box-shadow: 0 2px 6px rgba(224, 60, 78, 0.35);
    }}

    .cols-3 .discount-badge {{
      font-size: 9px;
      padding: 2px 5px;
      border-radius: 6px;
    }}

    .save-callout {{
      background: rgba(16, 185, 129, 0.92);
      color: #ffffff;
      font-size: 11px;
      font-weight: 800;
      padding: 3px 7px;
      border-radius: 8px;
      text-align: center;
    }}

    .cols-3 .save-callout {{
      font-size: 9px;
      padding: 2px 4px;
    }}

    .card-body {{
      padding: 10px;
      display: flex;
      flex-direction: column;
      flex: 1;
      gap: 6px;
    }}

    .cols-3 .card-body {{
      padding: 7px 6px;
      gap: 4px;
    }}

    .prod-name {{
      margin: 0;
      font-size: 13px;
      font-weight: 800;
      line-height: 1.32;
      color: var(--text-dark);
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
      cursor: pointer;
    }}

    .cols-3 .prod-name {{
      font-size: 10.5px;
      line-height: 1.25;
    }}

    .prod-intro {{
      margin: 0;
      font-size: 11px;
      line-height: 1.38;
      color: var(--text-dark-muted);
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }}

    .cols-3 .prod-intro {{
      display: none;
    }}

    .variant-box {{
      font-size: 10.5px;
      color: #334155;
      background: var(--surface-warm);
      padding: 4px 6px;
      border-radius: 7px;
      line-height: 1.3;
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }}

    .cols-3 .variant-box {{
      font-size: 9px;
      padding: 3px 4px;
      -webkit-line-clamp: 1;
    }}

    .price-block {{
      margin-top: auto;
      padding-top: 4px;
    }}

    .price-now {{
      font-size: 16px;
      font-weight: 900;
      color: var(--crimson);
      line-height: 1.15;
    }}

    .cols-3 .price-now {{
      font-size: 12.5px;
    }}

    .price-before {{
      font-size: 11px;
      color: #94a3b8;
      text-decoration: line-through;
      margin-top: 2px;
    }}

    .cols-3 .price-before {{
      font-size: 9.5px;
    }}

    .card-actions {{
      display: flex;
      gap: 5px;
      margin-top: 4px;
    }}

    .btn {{
      border: none;
      border-radius: 9px;
      font-size: 11px;
      font-weight: 700;
      padding: 7px 6px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 3px;
      transition: opacity 0.15s ease;
    }}

    .btn:active {{
      opacity: 0.82;
    }}

    .btn-add {{
      flex: 1;
      background: var(--bg-night);
      color: var(--gold);
    }}

    .btn-wa {{
      background: #16a34a;
      color: #ffffff;
      padding: 7px 8px;
    }}

    .cols-3 .btn {{
      font-size: 9.5px;
      padding: 5px 4px;
      border-radius: 7px;
    }}

    .cols-3 .btn-wa {{
      padding: 5px 5px;
    }}

    .cart-bar {{
      position: fixed;
      left: 12px;
      right: 12px;
      bottom: 12px;
      z-index: 30;
      background: linear-gradient(135deg, #162244, #0a0f1f);
      border: 1.5px solid var(--gold);
      border-radius: 18px;
      padding: 10px 14px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.55);
    }}

    .cart-info {{
      min-width: 0;
    }}

    .cart-count {{
      font-size: 12.5px;
      font-weight: 800;
      color: #ffffff;
    }}

    .cart-saved {{
      font-size: 11px;
      color: var(--gold);
      margin-top: 2px;
    }}

    .cart-open-btn {{
      background: linear-gradient(90deg, var(--gold), #ffe099);
      color: var(--bg-night);
      border: none;
      border-radius: 12px;
      padding: 9px 13px;
      font-size: 12px;
      font-weight: 800;
      cursor: pointer;
      white-space: nowrap;
    }}

    .modal-backdrop {{
      position: fixed;
      inset: 0;
      background: rgba(3, 7, 18, 0.72);
      backdrop-filter: blur(4px);
      z-index: 50;
      display: none;
      align-items: flex-end;
      justify-content: center;
    }}

    .modal-backdrop.show {{
      display: flex;
    }}

    .sheet {{
      width: 100%;
      max-width: 540px;
      max-height: 88vh;
      background: var(--surface-light);
      color: var(--text-dark);
      border-radius: 22px 22px 0 0;
      padding: 18px 16px 24px;
      overflow-y: auto;
      animation: slideUp 0.2s ease-out;
    }}

    @keyframes slideUp {{
      from {{ transform: translateY(40px); opacity: 0.5; }}
      to {{ transform: translateY(0); opacity: 1; }}
    }}

    .sheet-head {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 12px;
    }}

    .sheet-title {{
      margin: 0;
      font-size: 15.5px;
      font-weight: 800;
    }}

    .close-btn {{
      border: none;
      background: #e2e8f0;
      color: #1e293b;
      width: 30px;
      height: 30px;
      border-radius: 50%;
      font-size: 16px;
      font-weight: 700;
      cursor: pointer;
    }}

    .gallery-main {{
      width: 100%;
      height: 240px;
      border-radius: 14px;
      overflow: hidden;
      background: #f1f5f9;
      display: flex;
      align-items: center;
      justify-content: center;
      margin-bottom: 8px;
    }}

    .gallery-main img {{
      width: 100%;
      height: 100%;
      object-fit: contain;
    }}

    .gallery-thumbs {{
      display: flex;
      gap: 6px;
      overflow-x: auto;
      padding-bottom: 6px;
      margin-bottom: 10px;
    }}

    .gallery-thumbs:empty {{
      display: none;
    }}

    .g-thumb {{
      width: 48px;
      height: 48px;
      border-radius: 8px;
      overflow: hidden;
      border: 2px solid transparent;
      flex-shrink: 0;
      cursor: pointer;
      background: #e2e8f0;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .g-thumb.active {{
      border-color: var(--crimson);
    }}

    .g-thumb img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
    }}

    .variant-pills {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin: 10px 0 14px;
    }}

    .v-pill {{
      border: 1.5px solid #cbd5e1;
      background: #ffffff;
      color: var(--text-dark);
      padding: 6px 11px;
      border-radius: 10px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }}

    .v-pill.active {{
      border-color: var(--bg-night);
      background: var(--bg-night);
      color: var(--gold);
    }}

    .cart-item {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 10px 0;
      border-bottom: 1px solid #e2e8f0;
    }}

    .qty-box {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: #f1f5f9;
      padding: 4px 8px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 800;
    }}

    .qty-btn {{
      border: none;
      background: #ffffff;
      width: 22px;
      height: 22px;
      border-radius: 50%;
      font-weight: 800;
      cursor: pointer;
    }}

    .summary-box {{
      background: var(--surface-warm);
      border-radius: 14px;
      padding: 12px;
      margin-top: 14px;
      font-size: 13px;
    }}

    .summary-row {{
      display: flex;
      justify-content: space-between;
      margin-bottom: 6px;
    }}

    .summary-row.highlight {{
      font-size: 15px;
      font-weight: 900;
      color: var(--crimson);
      margin-top: 6px;
      padding-top: 6px;
      border-top: 1px dashed #cbd5e1;
      margin-bottom: 0;
    }}

    .wa-submit-btn {{
      width: 100%;
      margin-top: 14px;
      padding: 12px;
      border: none;
      border-radius: 14px;
      background: #16a34a;
      color: #ffffff;
      font-size: 14px;
      font-weight: 800;
      cursor: pointer;
    }}

    .toast {{
      position: fixed;
      top: 16px;
      left: 50%;
      transform: translateX(-50%);
      background: rgba(15, 23, 42, 0.95);
      color: var(--gold);
      border: 1px solid var(--gold);
      padding: 8px 16px;
      border-radius: 999px;
      font-size: 12px;
      font-weight: 700;
      z-index: 80;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.2s ease;
    }}

    .toast.show {{
      opacity: 1;
    }}
  </style>
</head>
<body>
  <div id="toast" class="toast">已加入清单</div>

  <header class="hero">
    <div class="hero-top">
      <div class="cat-badge" aria-hidden="true">
        <svg width="34" height="34" viewBox="0 0 36 36" fill="none">
          <path d="M8 14L6 6L14 10C16.2 9.2 18.8 9.2 21 10L29 6L27 14C29.5 16.5 31 19.8 31 23C31 28.5 25.2 32 18 32C10.8 32 5 28.5 5 23C5 19.8 6.5 16.5 8 14Z" fill="#131c36" stroke="#f5c869" stroke-width="1.8"/>
          <circle cx="13.5" cy="19.5" r="2" fill="#f5c869"/>
          <circle cx="22.5" cy="19.5" r="2" fill="#f5c869"/>
          <path d="M10 26.5C13.5 28.5 22.5 28.5 26 26.5" stroke="#e03c4e" stroke-width="2.4" stroke-linecap="round"/>
          <circle cx="18" cy="29.5" r="2.2" fill="#f5c869"/>
        </svg>
      </div>
      <div class="brand-meta">
        <span class="brand-tag">日本商品馆 · 首波黑五特惠</span>
        <h1 class="brand-title">Neko Haul 日本代购</h1>
        <p class="brand-sub">Blue Label Black Friday Sale · IG @neko.haul · WA 014-3205376</p>
      </div>
    </div>

    <div class="sale-banner">
      <div class="sale-banner-text">
        <strong>哇！黑五价超香！</strong> 全场 <strong>37 折起</strong>，单款最高狂省 <strong>RM827</strong>，现货款式手慢无！
      </div>
      <span class="sale-pill">黑五狂降</span>
    </div>
  </header>

  <div class="toolbar">
    <div class="toolbar-row">
      <div class="filter-chips" id="filterChips">
        <button class="chip active" data-filter="all">全部 (30)</button>
        <button class="chip" data-filter="hotSave">狂省 RM500+</button>
        <button class="chip" data-filter="halfOff">5折及更低</button>
        <button class="chip" data-filter="bag">托特/单肩/斜挎包</button>
        <button class="chip" data-filter="wallet">钱包/护照夹</button>
      </div>
      <div class="view-toggle" role="group" aria-label="每行数量切换">
        <button class="view-btn active" id="btnCols2" onclick="setCols(2)">每行 2 个</button>
        <button class="view-btn" id="btnCols3" onclick="setCols(3)">每行 3 个</button>
      </div>
    </div>
    <div class="sub-bar">
      <span id="resultCount">共 30 款黑五特价商品</span>
      <select class="sort-select" id="sortSelect" onchange="renderGrid()">
        <option value="default">默认排序</option>
        <option value="saveDesc">省最多优先 (RM)</option>
        <option value="discountAsc">折扣最低优先</option>
        <option value="priceAsc">售价由低到高</option>
      </select>
    </div>
  </div>

  <main class="grid" id="productGrid"></main>

  <div class="cart-bar">
    <div class="cart-info">
      <div class="cart-count" id="cartSummaryText">已选 0 件 · 合计 RM0.00</div>
      <div class="cart-saved" id="cartSavedText">黑五累计省下 RM0.00</div>
    </div>
    <button class="cart-open-btn" onclick="openCartModal()">查看清单 &amp; 下单</button>
  </div>

  <div class="modal-backdrop" id="detailModal" onclick="backdropClose(event, 'detailModal')">
    <div class="sheet" id="detailSheet"></div>
  </div>

  <div class="modal-backdrop" id="cartModal" onclick="backdropClose(event, 'cartModal')">
    <div class="sheet" id="cartSheet"></div>
  </div>

  <script>
    const PRODUCTS = {json.dumps(products, ensure_ascii=False)};
    const WA_PHONE = "60143205376";
    const EXT_CANDIDATES = [".png", ".jpg", ".jpeg", ".webp"];

    let currentFilter = "all";
    let currentCols = 2;
    let cart = [];

    function fmtRM(val) {{
      return "RM" + Number(val).toLocaleString("en-US", {{
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
      }});
    }}

    // 若所有后缀均读取不到，直接移除该缩略图格子（.g-thumb），避免出现空白位或编号方块
    function handleThumbError(imgEl, basePath) {{
      let step = Number(imgEl.dataset.extStep || 0);
      step += 1;
      if (step < EXT_CANDIDATES.length) {{
        imgEl.dataset.extStep = String(step);
        imgEl.src = basePath + EXT_CANDIDATES[step];
      }} else {{
        const thumbEl = imgEl.closest(".g-thumb");
        if (thumbEl) thumbEl.remove();
        else imgEl.remove();
      }}
    }}

    function handleMainImgError(imgEl, basePath) {{
      let step = Number(imgEl.dataset.extStep || 0);
      step += 1;
      if (step < EXT_CANDIDATES.length) {{
        imgEl.dataset.extStep = String(step);
        imgEl.src = basePath + EXT_CANDIDATES[step];
      }} else {{
        const box = imgEl.closest(".gallery-main");
        if (box) box.style.display = "none";
      }}
    }}

    function showToast(msg) {{
      const el = document.getElementById("toast");
      el.textContent = msg;
      el.classList.add("show");
      setTimeout(() => el.classList.remove("show"), 1600);
    }}

    function setCols(cols) {{
      currentCols = cols;
      const grid = document.getElementById("productGrid");
      document.getElementById("btnCols2").classList.toggle("active", cols === 2);
      document.getElementById("btnCols3").classList.toggle("active", cols === 3);
      grid.classList.toggle("cols-3", cols === 3);
    }}

    document.getElementById("filterChips").addEventListener("click", (e) => {{
      const btn = e.target.closest(".chip");
      if (!btn) return;
      document.querySelectorAll(".chip").forEach((c) => c.classList.remove("active"));
      btn.classList.add("active");
      currentFilter = btn.dataset.filter;
      renderGrid();
    }});

    function getFilteredProducts() {{
      let list = [...PRODUCTS];
      if (currentFilter === "hotSave") {{
        list = list.filter((p) => p.saved >= 500);
      }} else if (currentFilter === "halfOff") {{
        list = list.filter((p) => p.pct_off >= 50);
      }} else if (currentFilter === "bag") {{
        list = list.filter((p) => !p.name.includes("钱包") && !p.name.includes("护照夹"));
      }} else if (currentFilter === "wallet") {{
        list = list.filter((p) => p.name.includes("钱包") || p.name.includes("护照夹"));
      }}

      const sortVal = document.getElementById("sortSelect").value;
      if (sortVal === "saveDesc") list.sort((a, b) => b.saved - a.saved);
      else if (sortVal === "discountAsc") list.sort((a, b) => b.pct_off - a.pct_off);
      else if (sortVal === "priceAsc") list.sort((a, b) => a.price - b.price);
      return list;
    }}

    function renderGrid() {{
      const list = getFilteredProducts();
      document.getElementById("resultCount").textContent = `显示 ${{list.length}} / 30 款黑五特价商品`;
      const grid = document.getElementById("productGrid");

      grid.innerHTML = list.map((p) => {{
        const firstVariant = p.variants.split("、")[0];
        const basePath = `${{p.folder}}/${{p.id}}a`;
        return `
          <article class="card">
            <div class="card-thumb" onclick="openDetail(${{p.id}})">
              <img src="${{basePath}}.png" data-ext-step="0" alt="${{escapeAttr(p.name)}}" onerror="handleMainImgError(this, '${{escapeAttr(basePath)}}')" />
              <div class="thumb-overlay">
                <span class="discount-badge">黑五 ${{p.zhe}} 折 · 省 ${{p.pct_off}}%</span>
                <div class="save-callout">立省 ${{fmtRM(p.saved)}}！</div>
              </div>
            </div>
            <div class="card-body">
              <h2 class="prod-name" onclick="openDetail(${{p.id}})">${{p.name}}</h2>
              <p class="prod-intro">${{p.intro}}</p>
              <div class="variant-box" title="${{p.variants}}">款式：${{p.variants}}</div>
              <div class="price-block">
                <div class="price-now">${{fmtRM(p.price)}}</div>
                <div class="price-before">原价 ${{fmtRM(p.before)}}</div>
              </div>
              <div class="card-actions">
                <button class="btn btn-add" onclick="quickAdd(${{p.id}}, '${{escapeAttr(firstVariant)}}')">＋ 加入</button>
                <button class="btn btn-wa" onclick="directWA(${{p.id}}, '${{escapeAttr(p.variants)}}')">WA</button>
              </div>
            </div>
          </article>
        `;
      }}).join("");
    }}

    function escapeAttr(str) {{
      return String(str).replace(/'/g, "\\\\'").replace(/"/g, "&quot;");
    }}

    function quickAdd(id, variant) {{
      const prod = PRODUCTS.find((x) => x.id === id);
      if (!prod) return;
      const existing = cart.find((c) => c.id === id && c.variant === variant);
      if (existing) {{
        existing.qty += 1;
      }} else {{
        cart.push({{
          id: prod.id,
          name: prod.name,
          price: prod.price,
          before: prod.before,
          saved: prod.saved,
          variant,
          qty: 1
        }});
      }}
      updateCartBar();
      showToast(`已加入：${{prod.name.split(" ")[0]}} (${{variant}})`);
    }}

    function updateCartBar() {{
      const totalQty = cart.reduce((s, item) => s + item.qty, 0);
      const totalPrice = cart.reduce((s, item) => s + item.price * item.qty, 0);
      const totalSaved = cart.reduce((s, item) => s + item.saved * item.qty, 0);

      document.getElementById("cartSummaryText").textContent =
        `已选 ${{totalQty}} 件 · 合计 ${{fmtRM(totalPrice)}}`;
      document.getElementById("cartSavedText").textContent =
        `黑五累计省下 ${{fmtRM(totalSaved)}}`;
    }}

    function openDetail(id) {{
      const p = PRODUCTS.find((x) => x.id === id);
      if (!p) return;
      const variantList = p.variants.split("、").map((v) => v.trim()).filter(Boolean);
      let selectedVariant = variantList[0] || "现货款式";
      const letters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j"];
      const galleryItems = letters.map((ch) => ({{
        label: `${{p.id}}${{ch}}`,
        base: `${{p.folder}}/${{p.id}}${{ch}}`
      }}));

      const sheet = document.getElementById("detailSheet");
      sheet.innerHTML = `
        <div class="sheet-head">
          <h3 class="sheet-title">${{p.name}}</h3>
          <button class="close-btn" onclick="closeModal('detailModal')">×</button>
        </div>
        <div class="gallery-main" id="galleryMainBox">
          <img id="galleryMainImg" src="${{galleryItems[0].base}}.png" data-ext-step="0" alt="${{escapeAttr(p.name)}}" onerror="handleMainImgError(this, '${{escapeAttr(galleryItems[0].base)}}')" />
        </div>
        <div class="gallery-thumbs" id="galleryThumbs">
          ${{galleryItems.map((g, idx) => `
            <div class="g-thumb ${{idx === 0 ? "active" : ""}}" onclick="selectGallery(this, '${{escapeAttr(g.base)}}')">
              <img src="${{g.base}}.png" data-ext-step="0" alt="${{g.label}}" onerror="handleThumbError(this, '${{escapeAttr(g.base)}}')" />
            </div>
          `).join("")}}
        </div>
        <p style="margin:0 0 10px;font-size:13px;color:#334155;line-height:1.5;">${{p.intro}}</p>
        <div style="background:#fef2f2;border:1px solid #fecaca;border-radius:12px;padding:10px 12px;margin-bottom:12px;">
          <div style="font-size:12px;color:#991b1b;font-weight:700;">🔥 黑五超值价差：打折前 ${{fmtRM(p.before)}} → 现仅 ${{fmtRM(p.price)}}</div>
          <div style="font-size:15px;color:#dc2626;font-weight:900;margin-top:3px;">单件直接省下 ${{fmtRM(p.saved)}}（${{p.zhe}} 折 / 省 ${{p.pct_off}}%）</div>
        </div>
        <div style="font-size:12.5px;font-weight:800;">选择有货款式：</div>
        <div class="variant-pills" id="detailVariants">
          ${{variantList.map((v, idx) => `
            <button class="v-pill ${{idx === 0 ? "active" : ""}}" onclick="selectVariantPill(this, '${{escapeAttr(v)}}')">${{v}}</button>
          `).join("")}}
        </div>
        <div style="display:flex;gap:8px;">
          <button class="btn btn-add" style="flex:1;padding:11px;font-size:13px;border-radius:12px;" id="detailAddBtn">＋ 加入清单</button>
          <button class="btn btn-wa" style="padding:11px 14px;font-size:13px;border-radius:12px;" id="detailWaBtn">WhatsApp 预订</button>
        </div>
      `;

      window.selectGallery = (el, base) => {{
        document.querySelectorAll("#galleryThumbs .g-thumb").forEach((t) => t.classList.remove("active"));
        el.classList.add("active");
        const box = document.getElementById("galleryMainBox");
        const mainImg = document.getElementById("galleryMainImg");
        if (box) box.style.display = "flex";
        if (mainImg) {{
          mainImg.style.display = "block";
          mainImg.dataset.extStep = "0";
          mainImg.src = base + ".png";
          mainImg.onerror = () => handleMainImgError(mainImg, base);
        }}
      }};

      window.selectVariantPill = (el, v) => {{
        selectedVariant = v;
        document.querySelectorAll("#detailVariants .v-pill").forEach((b) => b.classList.remove("active"));
        el.classList.add("active");
      }};

      document.getElementById("detailAddBtn").onclick = () => {{
        quickAdd(p.id, selectedVariant);
        closeModal("detailModal");
      }};

      document.getElementById("detailWaBtn").onclick = () => {{
        const msg = encodeURIComponent(
          `你好 Neko Haul！我想预订 Blue Label 黑五特价款：\\n` +
          `• 商品：${{p.name}}\\n` +
          `• 款式：${{selectedVariant}}\\n` +
          `• 黑五售价：${{fmtRM(p.price)}}（原价 ${{fmtRM(p.before)}}，省 ${{fmtRM(p.saved)}}）`
        );
        window.open(`https://wa.me/${{WA_PHONE}}?text=${{msg}}`, "_blank");
      }};

      document.getElementById("detailModal").classList.add("show");
    }}

    function directWA(id, variants) {{
      const p = PRODUCTS.find((x) => x.id === id);
      if (!p) return;
      const msg = encodeURIComponent(
        `你好 Neko Haul！我想咨询/预订 Blue Label 黑五特价款：\\n` +
        `• 商品：${{p.name}}\\n` +
        `• 有货款式：${{variants}}\\n` +
        `• 黑五售价：${{fmtRM(p.price)}}（原价 ${{fmtRM(p.before)}}，现省 ${{fmtRM(p.saved)}}）`
      );
      window.open(`https://wa.me/${{WA_PHONE}}?text=${{msg}}`, "_blank");
    }}

    function openCartModal() {{
      const sheet = document.getElementById("cartSheet");
      if (cart.length === 0) {{
        sheet.innerHTML = `
          <div class="sheet-head">
            <h3 class="sheet-title">我的清单</h3>
            <button class="close-btn" onclick="closeModal('cartModal')">×</button>
          </div>
          <p style="color:#64748b;font-size:13px;text-align:center;padding:24px 0;">
            清单还是空的，快挑几款黑五超值 Blue Label 吧！
          </p>
        `;
      }} else {{
        const totalQty = cart.reduce((s, i) => s + i.qty, 0);
        const totalPrice = cart.reduce((s, i) => s + i.price * i.qty, 0);
        const totalBefore = cart.reduce((s, i) => s + i.before * i.qty, 0);
        const totalSaved = cart.reduce((s, i) => s + i.saved * i.qty, 0);

        sheet.innerHTML = `
          <div class="sheet-head">
            <h3 class="sheet-title">我的清单 (${{totalQty}} 件)</h3>
            <button class="close-btn" onclick="closeModal('cartModal')">×</button>
          </div>
          <div>
            ${{cart.map((item, idx) => `
              <div class="cart-item">
                <div style="flex:1;min-width:0;">
                  <div style="font-size:13px;font-weight:800;">${{item.name}}</div>
                  <div style="font-size:11px;color:#64748b;">款式：${{item.variant}} · 单件省 ${{fmtRM(item.saved)}}</div>
                  <div style="font-size:12.5px;font-weight:800;color:#e03c4e;margin-top:2px;">${{fmtRM(item.price * item.qty)}}</div>
                </div>
                <div class="qty-box">
                  <button class="qty-btn" onclick="changeQty(${{idx}}, -1)">-</button>
                  <span>${{item.qty}}</span>
                  <button class="qty-btn" onclick="changeQty(${{idx}}, 1)">+</button>
                </div>
              </div>
            `).join("")}}
          </div>
          <div class="summary-box">
            <div class="summary-row"><span>原价合计</span><span>${{fmtRM(totalBefore)}}</span></div>
            <div class="summary-row" style="color:#059669;font-weight:700;"><span>黑五总共省下</span><span>-${{fmtRM(totalSaved)}}</span></div>
            <div class="summary-row highlight"><span>黑五实付总额</span><span>${{fmtRM(totalPrice)}}</span></div>
          </div>
          <button class="wa-submit-btn" onclick="sendCartToWA()">一键发送清单到 WhatsApp 下单</button>
        `;
      }}
      document.getElementById("cartModal").classList.add("show");
    }}

    function changeQty(idx, delta) {{
      if (!cart[idx]) return;
      cart[idx].qty += delta;
      if (cart[idx].qty <= 0) cart.splice(idx, 1);
      updateCartBar();
      openCartModal();
    }}

    function sendCartToWA() {{
      const totalPrice = cart.reduce((s, i) => s + i.price * i.qty, 0);
      const totalSaved = cart.reduce((s, i) => s + i.saved * i.qty, 0);
      const lines = cart.map((i, n) =>
        `${{n + 1}}. ${{i.name}} (${{i.variant}}) x${{i.qty}} = ${{fmtRM(i.price * i.qty)}} [省 ${{fmtRM(i.saved * i.qty)}}]`
      ).join("\\n");

      const text = encodeURIComponent(
        `你好 Neko Haul (@neko.haul)！这是我的 Blue Label Black Friday Sale 选购清单：\\n\\n` +
        `${{lines}}\\n\\n` +
        `• 共省下：${{fmtRM(totalSaved)}}\\n` +
        `• 折后合计：${{fmtRM(totalPrice)}}`
      );
      window.open(`https://wa.me/${{WA_PHONE}}?text=${{text}}`, "_blank");
    }}

    function closeModal(id) {{
      document.getElementById(id).classList.remove("show");
    }}

    function backdropClose(e, id) {{
      if (e.target.id === id) closeModal(id);
    }}

    renderGrid();
    updateCartBar();
  </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_code)

print("Updated index.html to remove missing thumbnail slots (.g-thumb) automatically.")