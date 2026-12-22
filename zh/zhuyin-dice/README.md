# 注音擲擲叫

注音聯想派對遊戲：擲出兩顆骰子，輸入讀音同時含有這兩個注音符號的國字語詞。

## 模式

- **經典**：1～4 人，限時內想出越多詞越高分
- **淘汰**：2～4 人看同一組骰子輪流接詞，接不出來扣一顆心
- **每日**：每天所有人同一組題目，成績可複製分享
- **學習**：不限時，有提示、複習本和注音選擇題

## 在本機執行

遊戲會讀取 CSV 詞庫，所以要透過網頁伺服器開啟，不能直接點開 `index.html`：

```bash
python3 -m http.server 8000
```

然後開啟 <http://localhost:8000>。

## 檔案

| 檔案 | 內容 |
|---|---|
| `index.html` | 整個遊戲（畫面、樣式、程式） |
| `words.csv`、`chars.csv` | 產生出來的詞庫與單字讀音，請勿手動修改 |
| `hints.txt` | 人工精選的提示詞，要增減提示詞就改這裡 |
| `build_words.py` | 由小麥注音詞庫和 `hints.txt` 產生兩個 CSV |

重新產生詞庫：

```bash
git clone --depth 1 https://github.com/openvanilla/McBopomofo.git ../McBopomofo
```

```bash
python3 build_words.py ../McBopomofo/Source/Data .
```

## 授權

詞庫資料來自[小麥注音 McBopomofo](https://github.com/openvanilla/McBopomofo)，採 MIT 授權，見 `McBopomofo-LICENSE.txt`。
