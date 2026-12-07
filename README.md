# Ứng dụng phân tích thói quen nghe nhạc Spotify

**Bài tập môn Nhập môn Tin học và Lập trình**

| Sinh viên thực hiện | Nguyễn Xuân Quang |
| Mã số sinh viên | B26DCKH132 |
| Lớp | T26CQHT01-B |

## 1. Giới thiệu

Spotify cho phép người dùng tải về toàn bộ lịch sử nghe nhạc của mình dưới dạng
các tệp JSON. Nhưng dữ liệu thô này khó đọc trực tiếp và không cho người
dùng thấy được thói quen của chính mình. Đề tài xây dựng một ứng dụng desktop
bằng Python để đọc dữ liệu đó, làm sạch, phân tích và trình bày kết quả dưới
dạng biểu đồ trên một giao diện đồ họa.

Dữ liệu sử dụng là lịch sử nghe nhạc của bản thân trong khoảng một năm,
gồm hơn 14.000 lượt nghe.

## 2. Mục tiêu

- Đọc và làm sạch dữ liệu lịch sử nghe nhạc từ Spotify.
- Trả lời các câu hỏi về thói quen nghe nhạc: nghe nghệ sĩ nào nhiều nhất, nghe
  vào thời điểm nào, thói quen thay đổi ra sao theo thời gian, một lần nghe kéo
  dài bao lâu.
- Xây dựng giao diện đồ họa để người dùng khám phá dữ liệu.
- Vận dụng được các thư viện NumPy, Pandas, Tkinter, ...

## 3. Chức năng của ứng dụng

Ứng dụng gồm bốn trang, cùng một bộ lọc theo khoảng ngày áp dụng cho tất cả.

1. **Tổng quan:** tổng số lượt nghe, tổng số giờ nghe, số nghệ sĩ và số bài hát
   khác nhau, thời gian nghe trung bình mỗi ngày.
2. **Theo thời gian:** biểu đồ số lượt nghe theo giờ trong ngày, theo thứ trong
   tuần và số giờ nghe theo từng tháng.
3. **Nghệ sĩ:** danh sách top N nghệ sĩ (xếp theo phút nghe hoặc số lượt) và bảng
   top bài hát nghe nhiều nhất. Người dùng chọn N bằng thanh trượt.
4. **Phiên nghe:** các bài hát cách nhau dưới 30 phút được gom thành một phiên.
   Trang này thống kê số phiên, độ dài trung bình và phân bố độ dài phiên.

**Bộ lọc theo khoảng ngày** cho phép xem riêng một giai đoạn.
Để trống ô ngày kết thúc nghĩa là không giới hạn phía sau.

## 4. Ảnh minh họa

| Tổng quan | Theo thời gian |
|---|---|
| ![Tổng quan](screenshots/overview.png) | ![Theo thời gian](screenshots/time.png) |

| Nghệ sĩ | Phiên nghe |
|---|---|
| ![Nghệ sĩ](screenshots/artists.png) | ![Phiên nghe](screenshots/sessions.png) |

## 5. Công nghệ sử dụng

| Thành phần | Vai trò trong đề tài |
| Python 3.10+ | Ngôn ngữ lập trình |
| Pandas | Đọc, làm sạch, gom nhóm và thống kê dữ liệu |
| NumPy | Tính toán trên mảng số, là nền tảng của Pandas |
| Matplotlib | Vẽ biểu đồ |
| Tkinter | Xây dựng giao diện đồ họa (có sẵn trong Python) |

## 6. Phương pháp xử lý dữ liệu

**Đọc dữ liệu.** Chương trình tìm các tệp `StreamingHistory_music_*.json` trong
thư mục được chọn, đọc từng tệp và nối thành một bảng duy nhất. Bản xuất mở rộng
(`Streaming_History_Audio_*.json`) cũng được hỗ trợ bằng cách đổi tên cột về cùng
một dạng.

**Làm sạch dữ liệu.**
- Chuyển cột thời gian từ chuỗi ký tự sang kiểu thời gian và đổi từ giờ UTC sang
  giờ Việt Nam (UTC+7).
- Loại bỏ các dòng thiếu tên bài hoặc tên nghệ sĩ và các dòng trùng lặp.
- Bổ sung các cột phục vụ phân tích: số phút nghe, ngày, giờ, thứ, tháng và nhãn
  bỏ qua (dưới 30 giây).

**Phân tích.** Các thống kê được tính bằng thao tác gom nhóm (`groupby`) của
Pandas, ví dụ tổng phút nghe theo nghệ sĩ hoặc số lượt nghe theo giờ.

**Xác định phiên nghe.** Thời điểm bắt đầu mỗi bài được suy ra bằng cách lấy thời
điểm kết thúc trừ thời lượng đã nghe. Nếu khoảng cách giữa một bài và bài liền
trước từ 30 phút trở lên, bài đó mở đầu một phiên mới.

## 7. Một số nhận xét từ dữ liệu

> Phần này nên cập nhật theo kết quả thật khi bạn hoàn thiện báo cáo.

- Thói quen nghe tập trung vào khung giờ khuya, cao nhất quanh 23 giờ và kéo dài
  đến khoảng 3 giờ sáng.
- Tổng lượt nghe lớn hơn số bài khác nhau khoảng chín lần, cho thấy người dùng
  có xu hướng nghe lặp lại các bài quen thuộc.
- Phân bố độ dài phiên nghe lệch phải: phần lớn là các phiên ngắn dưới 15 phút,
  xen kẽ một số ít phiên kéo dài nhiều giờ.

## 8. Hướng dẫn cài đặt và chạy

**Yêu cầu:** Python 3.10 trở lên.

mở terminal tại thư mục gốc của project và chạy:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Sau khi cửa sổ mở ra, nhấn **Chọn thư mục dữ liệu** và chọn thư mục `sample_data`
để chạy thử với dữ liệu mẫu (8000 lượt nghe lấy ngẫu nhiên). Muốn phân tích dữ
liệu của chính mình, hãy chọn thư mục chứa các tệp `StreamingHistory_music_*.json`
tải từ Spotify (Account → Privacy settings → Download your data).

## 9. Cấu trúc thư mục

```
music-habits/
├── app.py            # Giao diện Tkinter
├── analysis.py       # Đọc, làm sạch và phân tích dữ liệu
├── notebooks/
│   └── explore.ipynb # Khám phá và thử nghiệm dữ liệu
├── sample_data/      # Dữ liệu mẫu để chạy thử
├── screenshots/      # Ảnh minh họa
├── requirements.txt
└── README.md
```

Chương trình được tổ chức thành hai phần tách biệt. Tệp `analysis.py` chỉ nhận
và trả về bảng dữ liệu, không phụ thuộc vào giao diện; tệp `app.py` đảm nhận việc
hiển thị. Cách tổ chức này giúp kiểm thử phần phân tích độc lập và có thể thay
giao diện mà không phải viết lại phần xử lý.

## 10. Hạn chế và hướng phát triển

**Hạn chế**
- Bản xuất dữ liệu một năm của Spotify không có thông tin bỏ qua bài, thiết bị
  hay chế độ phát ngẫu nhiên, nên ứng dụng dùng ngưỡng 30 giây để ước lượng
  lượt nghe dở.
- Thời gian trong dữ liệu là thời điểm kết thúc bài hát, nên giờ nghe được tính
  theo lúc kết thúc.
- Ngưỡng 30 phút để tách phiên nghe là quy ước do tác giả chọn.
- Dữ liệu cá nhân không được đưa lên kho mã nguồn vì lý do riêng tư.

**Hướng phát triển**
- Sử dụng bản xuất mở rộng để phân tích hành vi bỏ qua bài và thiết bị nghe.
- Thêm so sánh thói quen giữa các giai đoạn (ví dụ mùa thi và kỳ nghỉ).
- Cho phép xuất biểu đồ và báo cáo thống kê ra tệp.