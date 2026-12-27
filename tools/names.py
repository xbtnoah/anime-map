# Turns 14,000 Japanese/Chinese place notes into short English names. Dictionaries: JMdict / JMnedict (EDRDG)
import json,re,sqlite3,unicodedata,sys,math
from jamdict import Jamdict
from sudachipy import dictionary,tokenizer
import opencc
R=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'raw.json'))
c=sqlite3.connect(Jamdict().db_file)
S2T=opencc.OpenCC('s2t');T2J=opencc.OpenCC('t2jp')
tk=dictionary.Dictionary().create();MODE=tokenizer.Tokenizer.SplitMode.C
CJK=re.compile('[ぁ-んァ-ヶ一-龥々]')
# --- vocabulary
V={}
for l in '''駅 Station|站 Station|駅前 Station Square|駅前広場 Station Square|駅舎 Station Building|前駅 mae Station|ホーム Platform|番線 Platform|改札 Ticket Gate|改札口 Ticket Gate|改札前 Ticket Gate|中央改札 Central Gate|ロータリー Station Roundabout|バスターミナル Bus Terminal|バス停 Bus Stop|停留所 Stop|停留場 Tram Stop|バス乗り場 Bus Stop|公交站 Bus Stop|待合室 Waiting Room|時刻表 Timetable|券売機 Ticket Machines|操車場 Rail Yard|車庫 Depot|車両基地 Depot|線路 Rail Tracks|線路沿い Along the Tracks|高架下 Under the Tracks|高架 Overpass|高架橋 Viaduct|鉄橋 Rail Bridge|踏切 Railway Crossing|跡 Site|跡地 Site|旧 Old|新 New|本 Main
神社 Shrine|寺 Temple|神宮 Grand Shrine|大社 Grand Shrine|八幡宮 Hachimangu Shrine|八幡神社 Hachiman Shrine|天満宮 Tenmangu Shrine|稲荷神社 Inari Shrine|天神社 Tenjin Shrine|鳥居 Torii Gate|大鳥居 Great Torii|参道 Shrine Path|表参道 Main Approach|境内 Grounds|本殿 Main Hall|本堂 Main Hall|拝殿 Worship Hall|社務所 Shrine Office|手水舎 Water Pavilion|絵馬 Ema Boards|絵馬掛け Ema Boards|狛犬 Guardian Dogs|灯籠 Lanterns|楼門 Tower Gate|山門 Temple Gate|仁王門 Nio Gate|五重塔 Five-Story Pagoda|三重塔 Three-Story Pagoda|鐘楼 Bell Tower|地蔵 Jizo Statue|お地蔵さん Jizo Statue|六地蔵 Six Jizo Statues|墓地 Cemetery|霊園 Cemetery|墓 Grave|石碑 Stone Monument|石段 Stone Steps|石垣 Stone Wall|石畳 Stone Path
公園 Park|公园 Park|中央公園 Central Park|児童公園 Children's Park|児童遊園 Playground|海浜公園 Seaside Park|森林公園 Forest Park|運動公園 Sports Park|総合公園 Park|展望公園 Lookout Park|緑地 Green|緑道 Green Path|遊歩道 Promenade|散策路 Walking Path|遊具 Playground|滑り台 Slide|ブランコ Swings|ベンチ Bench|砂場 Sandbox|噴水 Fountain|噴水広場 Fountain Square|広場 Square|花壇 Flower Bed|池 Pond|庭園 Garden|日本庭園 Japanese Garden|植物園 Botanical Garden|花畑 Flower Field|東屋 Pavilion|四阿 Pavilion|藤棚 Wisteria Trellis|桜並木 Cherry Tree Lane|並木道 Tree-Lined Road|並木 Tree-Lined Street|イチョウ並木 Ginkgo Avenue|木 Tree|桜 Cherry Trees|竹林 Bamboo Grove|森 Forest|林 Woods|田んぼ Rice Fields|畑 Fields|牧場 Ranch|農園 Farm
橋 Bridge|大橋 Great Bridge|歩道橋 Footbridge|步道橋 Footbridge|人行天桥 Footbridge|天桥 Footbridge|跨線橋 Railway Overpass|陸橋 Overpass|吊橋 Suspension Bridge|吊り橋 Suspension Bridge|橋梁 Bridge|交差点 Intersection|十字路 Crossroads|十字路口 Intersection|路口 Intersection|三叉路 Fork in the Road|丁字路 T-Junction|T字路 T-Junction|横断歩道 Crosswalk|スクランブル交差点 Scramble Crossing|歩道 Sidewalk|車道 Road|道 Road|道路 Road|街道 Old Road|通り Street|大通り Avenue|路地 Alley|小路 Lane|小道 Path|坂 Slope|坂道 Sloping Road|階段 Stairs|楼梯 Stairs|トンネル Tunnel|隧道 Tunnel|地下道 Underpass|地下通路 Underground Passage|通路 Passage|連絡通路 Passage|ガード下 Railway Underpass|峠 Pass|カーブ Bend|ガードレール Guardrail|堤防 Embankment|土手 Riverbank|河川敷 Riverbed Park|河原 Riverbank|川沿い Riverside|川辺 Riverside|水門 Floodgate|水門橋 Floodgate Bridge|水路 Canal|運河 Canal|ダム Dam|貯水池 Reservoir|調整池 Pond|用水路 Canal|電柱 Utility Pole|鉄塔 Pylon|看板 Sign|標識 Road Sign|街灯 Street Light|信号 Traffic Light|信号機 Traffic Light|自動販売機 Vending Machine|自販機 Vending Machine|電話ボックス Phone Booth|公衆電話 Payphone|ポスト Mailbox|案内板 Sign|銅像 Statue|像 Statue|石像 Stone Statue|時計台 Clock Tower|時計塔 Clock Tower|からくり時計 Mechanical Clock|風車 Windmill|水車 Water Wheel|水車小屋 Water Mill|火の見櫓 Fire Lookout Tower|灯台 Lighthouse|桟橋 Pier|埠頭 Wharf|ふ頭 Wharf|防波堤 Breakwater|テトラポット Breakwater Blocks|船着場 Boat Landing|港 Port|漁港 Fishing Port|海岸 Beach|海岸線 Coastline|海 Sea|浜 Beach|浜辺 Beach|砂浜 Beach|海水浴場 Beach|岬 Cape|崎 Cape|島 Island|湾 Bay|湖 Lake|湖畔 Lakeside|川 River|滝 Waterfall|渓谷 Gorge|渓流 Stream|山 Mountain|山頂 Summit|登山口 Trailhead|登山道 Mountain Trail|火口 Crater|高原 Highlands|洞窟 Cave|温泉 Hot Spring|温泉街 Hot Spring Town|足湯 Foot Bath|銭湯 Public Bath|露天風呂 Open-Air Bath|旅館 Inn|民宿 Guesthouse|別館 Annex|本館 Main Building|新館 New Building|旧館 Old Building|展望台 Lookout|展望台入口 Lookout Entrance|展望デッキ Observation Deck|展望室 Observation Room|キャンプ場 Campground|スキー場 Ski Resort|釣り場 Fishing Spot|釣り堀 Fishing Pond
高校 High School|高等学校 High School|高等学院 High School|小学校 Elementary School|中学校 Middle School|大学 University|学園 Academy|学校 School|専門学校 Vocational School|幼稚園 Kindergarten|保育園 Nursery School|校舎 School Building|旧校舎 Old School Building|校門 School Gate|正門 Main Gate|裏門 Back Gate|門 Gate|体育館 Gymnasium|総合体育館 Gymnasium|グラウンド Sports Ground|グランド Sports Ground|運動場 Sports Ground|校庭 Schoolyard|教室 Classroom|音楽室 Music Room|部室 Club Room|食堂 Diner|屋上 Rooftop|キャンパス Campus|講堂 Auditorium|図書館 Library|図書室 Library|市立図書館 City Library|美術館 Art Museum|博物館 Museum|記念館 Memorial Hall|資料館 Museum|文学館 Literature Museum|科学館 Science Museum|水族館 Aquarium|動物園 Zoo|遊園地 Amusement Park|観覧車 Ferris Wheel|大観覧車 Ferris Wheel|劇場 Theater|映画館 Cinema|文化会館 Cultural Hall|市民会館 Civic Hall|会館 Hall|公民館 Community Center|体育場 Stadium|競技場 Stadium|陸上競技場 Athletics Stadium|野球場 Baseball Stadium|球場 Ballpark|武道館 Budokan|弓道場 Archery Hall|競馬場 Racecourse|競輪場 Velodrome|プール Swimming Pool|市民プール Public Pool|病院 Hospital|総合病院 General Hospital|市役所 City Hall|区役所 Ward Office|町役場 Town Hall|役場 Town Hall|県庁 Prefectural Office|都庁 Metropolitan Government Building|警察署 Police Station|交番 Police Box|派出所 Police Box|消防署 Fire Station|郵便局 Post Office|銀行 Bank|裁判所 Courthouse|空港 Airport|城 Castle|城跡 Castle Ruins|城址 Castle Ruins|天守閣 Castle Keep|本丸 Main Bailey|堀 Moat|お堀 Moat|皇居 Imperial Palace|教会 Church|市場 Market|卸売市場 Wholesale Market|場外市場 Outer Market|百貨店 Department Store|デパート Department Store|商店街 Shopping Street|銀座商店街 Shopping Street|商店 Shop|商店会 Shopping Street|本屋 Bookstore|書店 Bookstore|古書店 Used Bookstore|書房 Bookstore|酒店 Liquor Store|薬局 Pharmacy|花屋 Flower Shop|八百屋 Greengrocer|精肉店 Butcher Shop|パン屋 Bakery|和菓子屋 Sweets Shop|菓子店 Sweets Shop|喫茶店 Coffee Shop|珈琲店 Coffee Shop|珈琲 Coffee|茶屋 Teahouse|居酒屋 Izakaya|美容室 Hair Salon|理髪店 Barber|楽器店 Music Store|写真館 Photo Studio|売店 Shop|食堂前 Diner|弁当 Bento Shop|駐車場 Parking Lot|立体駐車場 Parking Garage|停车场 Parking Lot|駐輪場 Bike Parking|自転車道 Bike Path|自転車置き場 Bike Parking|倉庫 Warehouse|工場 Factory|工場夜景 Factory Lights|造船所 Shipyard|発電所 Power Plant|変電所 Substation|ガスタンク Gas Tank|本社 Head Office|本社ビル Headquarters|本店 Main Store|支店 Branch|店 Shop|マンション Apartments|アパート Apartments|団地 Housing Complex|住宅街 Residential Street|住宅地 Residential Area|住宅 House|民家 House|古民家 Old House|家 House|空き地 Empty Lot|工事現場 Construction Site|屋敷 Mansion|旧居 Former Home|邸 Residence|放送局 Broadcaster|ビル Building|タワー Tower|ホテル Hotel|センター Center|ドーム Dome|アリーナ Arena|スタジアム Stadium|スタジオ Studio|ライブハウス Live House|カフェ Cafe|レストラン Restaurant|ファミレス Family Restaurant|コンビニ Convenience Store|スーパー Supermarket|スーパーマーケット Supermarket|ドラッグストア Drugstore|ゲームセンター Game Arcade|ゲーセン Game Arcade|カラオケ Karaoke|ボウリング場 Bowling Alley|バッティングセンター Batting Center|ガソリンスタンド Gas Station|エスカレーター Escalator|エレベーター Elevator|ロッカー Lockers|コインロッカー Coin Lockers|トイレ Restrooms|公衆トイレ Public Restrooms|ショッピングモール Shopping Mall|ショッピングセンター Shopping Center|モール Mall|プロムナード Promenade|デッキ Deck|ペデストリアンデッキ Pedestrian Deck|テラス Terrace|フードコート Food Court|パーキングエリア Rest Area|サービスエリア Rest Area|道の駅 Roadside Station|インターチェンジ Interchange|ターミナル Terminal|フェリーターミナル Ferry Terminal|フェリー乗り場 Ferry Terminal|フェリー Ferry|ロープウェイ Ropeway|ロープウェー Ropeway|ケーブルカー Cable Car|モノレール Monorail|リフト Chairlift|オブジェ Sculpture|モニュメント Monument|モアイ像 Moai Statue|アーケード Arcade|アーチ Arch|ゲート Gate|エントランス Entrance|ロビー Lobby|ホール Hall|ホーム上 Platform|ベランダ Balcony|パーク Park|ガーデン Garden|プラザ Plaza|スクエア Square|マーケット Market|ストリート Street|ロード Road|ヒルズ Hills|シティ City|シティー City|ビーチ Beach|ブリッジ Bridge|マリーナ Marina|サーキット Circuit|グリーン Green|ミュージアム Museum|ギャラリー Gallery|シアター Theater|シネマ Cinema|ショップ Shop|ストア Store|クラブ Club|バー Bar|ラーメン Ramen|うどん Udon|そば Soba|寿司 Sushi|焼肉 Yakiniku|餃子 Gyoza|たい焼き Taiyaki
入口 Entrance|入り口 Entrance|出口 Exit|口 Exit|東口 East Exit|西口 West Exit|南口 South Exit|北口 North Exit|中央口 Central Exit|正面 Front|正面口 Main Exit|公園口 Park Exit|新南口 New South Exit|東西自由通路 East-West Passage|自由通路 Passage|電気街口 Electric Town Exit|電気街 Electric Town|ハチ公口 Hachiko Exit|東 East|西 West|南 South|北 North|中央 Central|東側 East Side|西側 West Side|南側 South Side|北側 North Side|東詰 East End|西詰 West End|南詰 South End|北詰 North End|第一 First|第二 Second|第三 Third|市 City|町 Town|村 Village|区 Ward|県 Prefecture|市立 City|区立 |県立 Prefectural|都立 Metropolitan|国立 National|町立 Town|私立 |総合 |株式会社 |有限会社 |夜景 Night View|風景 View|街並み Townscape|町並み Old Streets|古い町並み Old Town|古い町並 Old Town|都道 Tokyo Route|国道 Route|県道 Prefectural Route|号線 |号 |号館 Building|丁目 chome|番地 |階 F|大 Great|小 Small|上 Upper|下 Lower|跡公園 Park|観光案内所 Tourist Information|案内所 Information Center|観光協会 Tourist Office|集会所 Community Hall|駄菓子屋 Candy Shop|料理店 Restaurant|料亭 Restaurant|飯店 Hotel|酒造 Sake Brewery|酒蔵 Sake Brewery|醤油 Soy Sauce|工房 Workshop|製作所 Works|製菓 Confectionery|堂 do|屋 ya|亭 tei|荘 so|院 in|院内 Hospital|周辺一帯 Area|乙女ロード Otome Road|京都塔 Kyoto Tower|男坂 Stairs|須賀神社男坂 Suga Shrine Stairs|鎌倉高 Kamakura High School|鎌倉高校 Kamakura High School|鎌倉高校前駅 Kamakurakokomae Station|のりば Boarding Area|乗り場 Boarding Area|乗場 Boarding Area|出町柳 Demachiyanagi|道後温泉駅 Dogo Onsen Station|道後温泉 Dogo Onsen|道後温泉本館 Dogo Onsen Honkan|道後温泉駅前 Dogo Onsen Station Square|観光会館 Tourist Hall|壇前 |大吉山 Daikichiyama|大吉山展望台 Daikichiyama Lookout|フレッシュネスバーガー Freshness Burger|サブレ Sable|喫茶 Cafe|軽食 Snacks|芝生 Lawn|芝生エリア Lawn|エリア Area|プラス Plus|ストレージ Storage|銀杏並木 Ginkgo Avenue|パノラマタワー Panorama Tower|パノラマ Panorama|煙突 Chimney|高原 Kogen|味の素スタジアム Ajinomoto Stadium|味の素 Ajinomoto|南方向 South|オデヲン Odeon|人形町 Ningyocho|銀座七丁目 Ginza 7-chome|海峡ゆめ広場 Kaikyo Yume Square|ゆめ Yume|竜飛崎 Cape Tappi|公園椅子 Park Bench|椅子 Bench|亀老山 Kirosan|豊洲ぐるり公園 Toyosu Gururi Park|ぐるり Gururi|自宅 House|通学路 School Route|地区 Area|鍾乳洞 Limestone Cave|理容院 Barber|アンダーパス Underpass|アトリエ Atelier|付近 Area|公園前 Park|公園西 Park West|公園東 Park East|伏見稲荷 Fushimi Inari|市民 Citizens|市民病院 City Hospital|方面 Side|灯台 Lighthouse|燈台 Lighthouse|海遊館 Osaka Aquarium|自衛隊 Self-Defense Forces|陸上自衛隊 Ground Self-Defense Force|西武池袋線 Seibu Ikebukuro Line|池袋線 Ikebukuro Line|井の頭線 Inokashira Line|小田急線 Odakyu Line|旋转木马 Merry-Go-Round|メリーゴーランド Merry-Go-Round|レンタサイクル Bike Rental|高ボッチ高原 Takabotchi Highlands|高ボッチ山 Mount Takabotchi|高ボッチ Mount Takabotchi|近鉄奈良駅 Kintetsu Nara Station|高雄 Kaohsiung|大遠百 Department Store|会議室 Meeting Room|市内 City|川 River|第2 No. 2|第1 No. 1|第3 No. 3|ターミナル Terminal|客室 Guest Room|部屋 Room|旧本館 Old Main Building|東京都 Tokyo|まねきねこ Manekineko|カラオケまねきねこ Karaoke Manekineko|キヨスク Kiosk|グランドキヨスク Grand Kiosk|幼儿园 Kindergarten|学校 School|银座 Ginza|台灣 Taiwan|香港 Hong Kong|台北 Taipei|海底隧道 Undersea Tunnel|電車内 On the Train|电车内 On the Train|车内 On the Train|車内 On the Train|新幹線 Shinkansen|水上バス Water Bus|水上バス乗り場 Water Bus Pier|観光船 Sightseeing Boat|遊覧船 Sightseeing Boat|人力車 Rickshaw|月台 Platform|站台 Platform|站内 Inside the Station|駅構内 Inside the Station|構内 Station Hall|検票口 Ticket Gate|检票口 Ticket Gate|便利店 Convenience Store|医院 Hospital|酒店 Hotel|餐厅 Restaurant|咖啡店 Cafe|咖啡厅 Cafe|书店 Bookstore|铁路道口 Railway Crossing|道口 Railway Crossing|平交道 Railway Crossing|斜坡 Slope|台阶 Steps|长椅 Bench|沙滩 Beach|海边 Seaside|河边 Riverside|凉亭 Pavilion|涼亭 Pavilion|路牌 Road Sign|钟楼 Clock Tower|码头 Pier|摩天轮 Ferris Wheel|商店街入口 Shopping Street Entrance|大厅 Lobby|广场 Square|体育馆 Gymnasium|图书馆 Library|教堂 Church|展望台下 Below the Lookout'''.replace('\n','|').split('|'):
    k,_,v=l.partition(' ');V[k]=v
B={}
for l in '''セブンイレブン 7-Eleven|セブン-イレブン 7-Eleven|セブン・イレブン 7-Eleven|ローソン Lawson|ファミリーマート FamilyMart|ミニストップ Ministop|デイリーヤマザキ Daily Yamazaki|サンクス Sunkus|サークルK Circle K|マクドナルド McDonald's|麦当劳 McDonald's|モスバーガー MOS Burger|ロッテリア Lotteria|スターバックス Starbucks|スターバックスコーヒー Starbucks|ドトール Doutor|ドトールコーヒー Doutor|ドトールコーヒーショップ Doutor|サイゼリヤ Saizeriya|サイゼリア Saizeriya|ガスト Gusto|デニーズ Denny's|ジョナサン Jonathan's|ココス Coco's|ロイヤルホスト Royal Host|ジョイフル Joyfull|びっくりドンキー Bikkuri Donkey|ジョリーパスタ Jolly Pasta|吉野家 Yoshinoya|松屋 Matsuya|すき家 Sukiya|ケンタッキー KFC|ミスタードーナツ Mister Donut|サーティワン Baskin-Robbins|イオン Aeon|イオンモール Aeon Mall|イオンシネマ Aeon Cinema|イトーヨーカドー Ito-Yokado|西友 Seiyu|ダイエー Daiei|ドンキホーテ Don Quijote|ドン・キホーテ Don Quijote|ららぽーと LaLaport|ダイバーシティ東京 DiverCity Tokyo|ヨドバシカメラ Yodobashi Camera|ビックカメラ Bic Camera|ヤマダ電機 Yamada Denki|ベスト電器 Best Denki|ブックオフ Book Off|アニメイト Animate|とらのあな Toranoana|ゲーマーズ Gamers|メロンブックス Melonbooks|まんだらけ Mandarake|タワーレコード Tower Records|ツタヤ Tsutaya|タイトーステーション Taito Station|ラウンドワン Round1|セガ Sega|アドアーズ Adores|カラオケ館 Karaoke-kan|ビッグエコー Big Echo|カラオケの鉄人 Karaoke no Tetsujin|パルコ Parco|マルイ Marui|丸井 Marui|ルミネ Lumine|アトレ Atre|ルミネエスト Lumine Est|東急百貨店 Tokyu Department Store|三井のリパーク Mitsui Repark|三井リパーク Mitsui Repark|タイムズ Times Parking|東京ビッグサイト Tokyo Big Sight|东京国际展览中心 Tokyo Big Sight|国際展示場 Tokyo Big Sight|東京タワー Tokyo Tower|东京塔 Tokyo Tower|東京スカイツリー Tokyo Skytree|スカイツリー Tokyo Skytree|晴空塔 Tokyo Skytree|东京晴空塔 Tokyo Skytree|東京駅 Tokyo Station|サンシャインシティ Sunshine City|サンシャイン水族館 Sunshine Aquarium|サンシャイン60 Sunshine 60|サンシャイン60通り Sunshine 60 Street|サンシャイン Sunshine|お台場海浜公園 Odaiba Seaside Park|お台場 Odaiba|台場 Daiba|レインボーブリッジ Rainbow Bridge|鴨川デルタ Kamogawa Delta|秋葉原ラジオ会館 Akihabara Radio Kaikan|ラジオ会館 Radio Kaikan|フジテレビ Fuji TV|テレビ朝日 TV Asahi|東京ドーム Tokyo Dome|東京ドームシティ Tokyo Dome City|東京ディズニーランド Tokyo Disneyland|横浜ランドマークタワー Yokohama Landmark Tower|ランドマークタワー Landmark Tower|パシフィコ横浜 Pacifico Yokohama|みなとみらい Minato Mirai|コスモワールド Cosmo World|よこはまコスモワールド Cosmo World|赤レンガ倉庫 Red Brick Warehouse|横浜赤レンガ倉庫 Yokohama Red Brick Warehouse|山下公園 Yamashita Park|港の見える丘公園 Harbor View Park|港の见える丘公园 Harbor View Park|江ノ島 Enoshima|江の島 Enoshima|江ノ電 Enoden|江ノ島電鉄 Enoden|七里ヶ浜 Shichirigahama|渋谷ヒカリエ Shibuya Hikarie|渋谷スクランブルスクエア Shibuya Scramble Square|渋谷スクランブル交差点 Shibuya Scramble Crossing|センター街 Center Gai|渋谷センター街 Shibuya Center Gai|ハチ公像 Hachiko Statue|忠犬ハチ公像 Hachiko Statue|ハチ公 Hachiko|ハチ公前広場 Hachiko Square|井の頭公園 Inokashira Park|井の頭恩賜公園 Inokashira Park|代々木公園 Yoyogi Park|新宿御苑 Shinjuku Gyoen|上野公園 Ueno Park|上野恩賜公園 Ueno Park|雷門 Kaminarimon Gate|浅草寺 Sensoji Temple|仲見世 Nakamise Street|明治神宮 Meiji Shrine|竹下通り Takeshita Street|歌舞伎町 Kabukicho|思い出横丁 Omoide Yokocho|新宿ゴールデン街 Golden Gai|清水寺 Kiyomizu Temple|金閣寺 Kinkakuji Temple|銀閣寺 Ginkakuji Temple|伏見稲荷大社 Fushimi Inari Shrine|嵐山 Arashiyama|渡月橋 Togetsukyo Bridge|平等院 Byodo-in Temple|宇治橋 Uji Bridge|京都タワー Kyoto Tower|鴨川 Kamo River|道頓堀 Dotonbori|通天閣 Tsutenkaku Tower|大阪城 Osaka Castle|梅田スカイビル Umeda Sky Building|あべのハルカス Abeno Harukas|小田急 Odakyu|京急 Keikyu|京王 Keio|東急 Tokyu|西武 Seibu|東武 Tobu|京成 Keisei|阪急 Hankyu|近鉄 Kintetsu|京阪 Keihan|都営 Toei|りんかい線 Rinkai Line|ゆりかもめ Yurikamome|山手線 Yamanote Line|中央線 Chuo Line|神田川 Kanda River|隅田川 Sumida River|多摩川 Tama River|荒川 Arakawa River|目黒川 Meguro River|東京 Tokyo|京都 Kyoto|大阪 Osaka|神戸 Kobe|横浜 Yokohama|秋葉原 Akihabara|渋谷 Shibuya|涩谷 Shibuya|涉谷 Shibuya|新宿 Shinjuku|池袋 Ikebukuro|下北沢 Shimokitazawa|日比谷 Hibiya|銀座 Ginza|豊洲 Toyosu|有明 Ariake|吉祥寺 Kichijoji|高円寺 Koenji|三鷹 Mitaka|国分寺 Kokubunji|立川 Tachikawa|八王子 Hachioji|高尾 Takao|鎌倉 Kamakura|藤沢 Fujisawa|熱海 Atami|伊豆 Izu|沼津 Numazu|富士山 Mount Fuji|箱根 Hakone|日光 Nikko|秩父 Chichibu|川越 Kawagoe|大宮 Omiya|千葉 Chiba|銚子 Choshi|仙台 Sendai|札幌 Sapporo|函館 Hakodate|小樽 Otaru|名古屋 Nagoya|金沢 Kanazawa|高山 Takayama|飛騨 Hida|広島 Hiroshima|尾道 Onomichi|竹原 Takehara|小豆島 Shodoshima|福岡 Fukuoka|博多 Hakata|長崎 Nagasaki|沖縄 Okinawa|那覇 Naha|前橋 Maebashi|大洗 Oarai|宇治 Uji|奈良 Nara|姫路 Himeji|西宮 Nishinomiya|甲府 Kofu|松本 Matsumoto|諏訪 Suwa|軽井沢 Karuizawa|城端 Johana|湯涌 Yuwaku|ふもとっぱら Fumotoppara|集英社 Shueisha|講談社 Kodansha|小学館 Shogakukan|角川 Kadokawa|秩父鉄道 Chichibu Railway|昇龍 Rising Dragon|イオンモール高岡 Aeon Mall Takaoka|スポーツ Sports|スポーツセンター Sports Center|スポーツクラブ Sports Club|ハッピーロード Happy Road|国際 International|空 Sky|スカイ Sky|サンロード Sun Road|ロトハウス Lotto Shop|宝くじ Lottery|宝くじ売り場 Lottery Booth|ワシントンホテル Washington Hotel|プリンスホテル Prince Hotel|東横イン Toyoko Inn|アパホテル APA Hotel|さくら Sakura|けやき Keyaki|みなと Minato'''.replace('\n','|').split('|'):
    k,_,v=l.partition(' ');B[k]=v
V.update(B)
LOC={'前':'In front of','付近':'Near','附近':'Near','近く':'Near','の近く':'Near','近辺':'Near','隣':'Next to','横':'Next to','脇':'Next to','裏':'Behind','裏手':'Behind','手前':'Near','向かい':'Opposite','対面':'Opposite','对面':'Opposite','対岸':'Across from','周辺':'Around','周边':'Around','一帯':'Around','内':'Inside','の中':'Inside','中':'Inside','車内':'On the train at','下':'Under','の下':'Under','上':'On top of','遠景':'View of','远眺':'View of','全景':'View of','方面':'Toward','沿い':'Along','辺り':'Around','あたり':'Around','外':'Outside','外観':'','先':'Past','角':'Corner of','曲がり角':'Corner of','眺望':'View from'}
def deoo(s): # JMnedict keeps plain Hepburn, only shorten long vowels
    s=unicodedata.normalize('NFKD',s);s=''.join(x for x in s if not unicodedata.combining(x)).replace("'",'');s=re.sub(' Co\\..*| Inc\\..*','',s)
    s=re.sub(r'\s*\(.*?\)','',s);s=re.sub(r'(?i)ou','o',s);s=re.sub(r'(?i)(o)o(?![a-z]*k\b)',r'\1',s);return re.sub('uu','u',s).strip()
KT=dict(zip('アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲンガギグゲゴザジズゼゾダヂヅデドバビブベボパピプペポヴァィゥェォ','a i u e o ka ki ku ke ko sa shi su se so ta chi tsu te to na ni nu ne no ha hi fu he ho ma mi mu me mo ya yu yo ra ri ru re ro wa o n ga gi gu ge go za ji zu ze zo da ji zu de do ba bi bu be bo pa pi pu pe po vu a i u e o'.split()))
def roma(s):
    s=''.join(chr(ord(x)+96) if 'ぁ'<=x<='ん' else x for x in s);o='';g=0;i=0
    while i<len(s):
        x=s[i];n=s[i+1] if i+1<len(s) else ''
        if x=='ッ':g=1;i+=1;continue
        if x=='ー':i+=1;continue
        r=KT.get(x)
        if r is None:o+=x;i+=1;continue
        if n and n in 'ャュョ':r=(r[:-1] if r in('shi','chi','ji') else r[:-1]+'y')+{'ャ':'a','ュ':'u','ョ':'o'}[n];i+=1
        elif n and n in 'ァィェォ' and x in 'フヴテデウシジチ':r={'フ':'f','ヴ':'v','テ':'t','デ':'d','ウ':'w','シ':'sh','ジ':'j','チ':'ch'}[x]+KT[n];i+=1
        if g:r=('t' if r.startswith('ch') else r[0])+r;g=0
        o+=r;i+=1
    o=o.replace('ou','o').replace('oo','o').replace('uu','u');return o[:1].upper()+o[1:]
cache={}
def ne(k,surname=False):
    q=(k,surname)
    if q in cache:return cache[q]
    r=c.execute("select t.ID,(select group_concat(text,'/') from NETransGloss g where g.tid=t.ID),(select group_concat(text) from NETransType y where y.tid=t.ID) from NEKanji k join NETranslation t on t.idseq=k.idseq where k.text=?",(k,)).fetchall()
    if not r and not re.search('[一-龥]',k):
        r=c.execute("select t.ID,(select group_concat(text,'/') from NETransGloss g where g.tid=t.ID),(select group_concat(text) from NETransType y where y.tid=t.ID) from NEKana k join NETranslation t on t.idseq=k.idseq where k.text=? and not exists(select 1 from NEKanji z where z.idseq=k.idseq)",(k,)).fetchall()
    ok={'place','station','company','organization','product','unclass'}|({'surname'} if surname else set())
    L=[deoo((g or '').split('/')[0]) for _,g,y in r if set((y or '').split(','))&ok]
    L=[x for x in L if x]
    if L and len(k)>2 and k not in V:
        for z in range(1,len(k)-1):
            if len(k[z:])>1 and k[z:] in V and V[k[z:]] and not re.search(r' ',L[0]):
                h=ne(k[:z]) or ne(k[:z],True)
                if h or z>1:L=[(h[0] if h else roma(''.join(x.reading_form() for x in tk.tokenize(k[:z],MODE))))+' '+V[k[z:]]]
                break
    if len(k)>1 and re.search('[一-龥]',k):
        st=c.execute("select (select group_concat(text,'/') from NETransGloss g where g.tid=t.ID) from NEKanji k join NETranslation t on t.idseq=k.idseq where k.text=?",(k+'駅',)).fetchall() if not k.endswith('駅') else []
        if st:L=[deoo(st[0][0].split('/')[0]).replace(' Station','')]+L
    def en(x):
        if ' ' in x or '-' in x:return x.replace('-ji Temple','ji Temple')
        if k.endswith('橋'):return re.sub('(bashi|hashi|kyo)$','',x)+' Bridge' if len(k)>2 or len(x)>7 else x
        if k.endswith('寺') and re.search('(ji|dera|tera)$',x):return x+' Temple'
        if k.endswith('川') and len(k)>2 and re.search('(gawa|kawa)$',x):return x
        return x
    if len(k)>1:L=[en(x) for x in L]
    cache[q]=L;return L
def loan(k):
    r=c.execute("select g.text from Kana k join Sense s on s.idseq=k.idseq join SenseGloss g on g.sid=s.ID where k.text=? order by k.idseq,s.ID limit 1",(k,)).fetchone()
    if r:
        x=re.sub(r'\s*\(.*?\)','',r[0]).strip()
        if len(x)<18 and x.count(' ')<2:return ' '.join(w[:1].upper()+w[1:] for w in x.split())
def noun(k):
    r=c.execute("select g.text from Kanji k join Sense s on s.idseq=k.idseq join SenseGloss g on g.sid=s.ID where k.text=? order by k.idseq,s.ID limit 1",(k,)).fetchone()
    if r:
        x=re.sub(r'\s*\(.*?\)','',r[0]).strip()
        if len(x)<20 and x.count(' ')<2 and not re.search('^to |[^A-Za-z \\-]',x):return ' '.join(w[:1].upper()+w[1:] for w in x.split())
BAD=re.compile('決斗|决斗|合流|会い|監視|场景|場景|画面|海报|海報|分镜|镜头|候補|不明|未確認|推測|参考|回想|集合場所|シーン|話|人物|男主|女主|拍摄|拍攝|取景|機位|机位|战斗|戦闘|死|殺|杀|自殺|埋|吻|キス')
def name(raw):
    s=unicodedata.normalize('NFKC',raw).replace('\u200b','').replace('\u200c','').strip()
    if not s:return ''
    s=re.sub(r'^[\(\[（]?(EP|ep|第)?\s*\d+[-ー~話集]\s*\d*[\)\]）]?[\s:：]*','',s);s=re.sub(r'^\d+[\.、]\s*','',s)
    m=re.match(r'^[『「](.+?)[』」]$',s);s=m.group(1) if m else s
    s=re.sub(r'\(.*?(\)|$)|【.*?】|\[.*?\]|〜.*|～.*|~.*','',s).strip(' 　・-_→')
    s=re.sub(r'[①-⑳⓪]|(?<=[^\d\s番第])\s*\d{1,2}$|の?(その|写真|图|場面)\d*$','',s).strip()
    if not s:return ''
    if not CJK.search(s):
        if not re.search('[A-Za-z]{3}',s) or len(s)>48 or re.match(r'(?i)^(ed|op|ep|pv|cv|img|dsc|scene|cut|unknown|test|jr)[\s\d_:-]*$',s):return ''
        return ' '.join(w if len(w)>3 and w.isupper() or not w.islower() else w.capitalize() if len(w)>3 or i==0 else w for i,w in enumerate(s.split()))
    if BAD.search(s) or len(s)>24:return ''
    if s in V:return V[s]
    j=s
    if not re.search('[ぁ-んァ-ヶ]',s):
        if s.endswith('站'):s=s[:-1]+'駅'
        j=T2J.convert(S2T.convert(s)) if not ne(s) else s
    pre=''
    j=re.sub(r'\s+','',j)
    for _ in range(2):
        for k in sorted(LOC,key=len,reverse=True):
            if j.endswith(k) and len(j)-len(k)>=2 and j not in V and not ne(j) and not (k in('上','下','中','前','内','先','角','横','外') and (V.get(j[-2:]) or V.get(j[-3:]))):
                if not pre:pre=LOC[k]
                j=j[:-len(k)].rstrip('の');break
    T=list(tk.tokenize(j,MODE));out=[];i=0;bad=0
    # finer pieces when the long word is unknown
    P=[]
    for t in T:
        if len(t.surface())>3 and t.surface() not in V and not ne(t.surface()):P+=list(t.split(tokenizer.Tokenizer.SplitMode.A)) or [t]
        else:P.append(t)
    T=P
    while i<len(T):
        hit=None
        for e in range(min(len(T),i+7),i,-1):
            w=''.join(t.surface() for t in T[i:e])
            if w in V and not(i==0 and e<len(T) and w in '東西南北上下大小本新口町村市山川島森林桜木家池港'):hit=V[w];break
            if len(w)>1:
                L=ne(w)
                if L:
                    if len(L)>1 and e-i==1:
                        rd=roma(T[i].reading_form()).lower();L.sort(key=lambda x:x.lower()!=rd)
                    hit=L[0];break
        if hit is not None:out.append(hit);i=e;continue
        t=T[i];i+=1;w=t.surface();p=t.part_of_speech()[0]
        if p in('補助記号','空白','記号'):continue
        if p=='助詞':
            if w in('の','と','&'):continue
            return ''
        if p in('動詞','助動詞','形容詞','副詞','代名詞','接続詞','連体詞','感動詞'):return ''
        if re.fullmatch('[A-Za-z0-9&\\-\\.\']+',w):out.append(w);continue
        if re.fullmatch('[ァ-ヶー・]+',w):
            x=loan(w)
            if x:out.append(x)
            else:out.append(roma(w));bad+=1
            continue
        # word ends with something we know
        for k in range(1,len(w)):
            if w[k:] in V and len(w[k:])>1:
                a=ne(w[:k],True);out.append(a[0] if a else roma(''.join(x.reading_form() for x in tk.tokenize(w[:k],MODE))));out.append(V[w[k:]]);break
        else:
            if t.is_oov():return ''
            x=noun(w) if len(w)>1 and t.part_of_speech()[1]=='普通名詞' else None
            if x:out.append(x)
            else:out.append(roma(t.reading_form()));bad+=1
    o=[]
    for w in out:
        if not w:continue
        if w in('do','ya','tei','so','in','chome','mae Station') and o:
            o[-1]+=(' mae Station' if w=='mae Station' else ('-'+w if w=='chome' else w));continue
        if w=='F' and o and o[-1].isdigit():o[-1]+='F';continue
        for a in ('Temple','Shrine','Bridge','Station','Building','Park','River'):
            if o and w==a and o[-1].endswith(a):break
        else:o.append(w);continue
    if not o or bad>2 or len(o)>6:return ''
    r=' '.join(o)
    r=re.sub(r'(\w{3,}?)(?:eki)\b(?! Station)',r'\1 Station',r);r=re.sub(r'koenmae','koen-mae',r);r=r.replace('Station Square Station Roundabout','Station Roundabout').replace(' Fukin ',' ').replace('Inari Station','Inari Station')
    if re.search(r'\b(Koshiki|Koshiki|Illustration|Chapter|Episode|Unknown|Protagonist|Boku|Watashi|Poster|Anime|Manga|Character|Birthday|Kiss)\b',r):return ''
    r=re.sub(r'\b(\w+)( \1\b)+',r'\1',r)
    r=re.sub(r'(.+) (Route) (\d+)',r'\1 \2 \3',r)
    if pre:r=pre+' '+r
    r=r[:1].upper()+r[1:]
    if CJK.search(r) or len(r)>46 or not re.search('[A-Za-z]{3}',r) :return ''
    return r
