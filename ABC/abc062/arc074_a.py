H, W = map(int, input().split())

ans = float("inf")

h = H // 3
#T字の分け目で分ける場合
areas = [h * W, (H - h) * (W // 2), (H - h) * (W - W // 2)]
ans = min(ans, max(areas) - min(areas))

#横向きの分け目2つで分ける場合
areas = [h * W, (H - h) // 2 * W, (H - h - (H - h) // 2) * W]
ans = min(ans, max(areas) - min(areas))

h = H // 3 + 1
#T字の分け目で分ける場合
areas = [h * W, (H - h) * (W // 2), (H - h) * (W - W // 2)]
ans = min(ans, max(areas) - min(areas))

#横向きの分け目2つで分ける場合
areas = [h * W, (H - h) // 2 * W, (H - h - (H - h) // 2) * W]
ans = min(ans, max(areas) - min(areas))

w = W // 3
#T字の分け目で分ける場合
areas = [H * w, (H // 2) * (W - w), (H - H // 2) * (W - w)]
ans = min(ans, max(areas) - min(areas))

#縦向きの分け目2つで分ける場合
areas = [H * w, H * ((W - w) // 2), H * (W - w - (W - w) // 2)]
ans = min(ans, max(areas) - min(areas))

w = W // 3 + 1
#T字の分け目で分ける場合
areas = [H * w, (H // 2) * (W - w), (H - H // 2) * (W - w)]
ans = min(ans, max(areas) - min(areas))

#縦向きの分け目2つで分ける場合
areas = [H * w, H * ((W - w) // 2), H * (W - w - (W - w) // 2)]
ans = min(ans, max(areas) - min(areas))

print(ans)