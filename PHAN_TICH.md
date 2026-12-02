Phân tích và thiết kế Circle K Cash Book CLI

Mỗi giao dịch gồm mã giao dịch, loại THU hoặc CHI và số tiền tính bằng đồng. Sổ xếp theo thứ tự ghi. Khi mở ca, chương trình lấy bản sao sáu giao dịch mẫu từ GD001 đến GD006. Quỹ đầu ca là 2.000.000đ.

Chức năng 1 – Xem sổ quỹ

Chọn 1 để xem toàn bộ giao dịch theo thứ tự ghi. Mỗi dòng in mã, loại, số tiền và số dư ngay sau giao dịch. Ví dụ, dòng đầu tiên là GD001 | THU | 450.000đ | số dư 2.450.000đ.

Chọn 2 rồi nhập k để xem tối đa k giao dịch gần nhất, mới nhất trước. Mỗi dòng in mã, loại và số tiền. Nếu k lớn hơn số giao dịch hiện có, chương trình in toàn bộ theo thứ tự mới nhất trước. Nếu k không phải số nguyên dương, chương trình in Lỗi: Số giao dịch phải là số nguyên dương.

Chức năng 2 – Ghi giao dịch

Người dùng nhập loại giao dịch và số tiền. Chương trình bỏ khoảng trắng ở hai đầu loại giao dịch và đổi thành chữ in hoa. Số tiền phải là số nguyên dương tính bằng đồng. Giao dịch hợp lệ được thêm vào cuối sổ. Mã tự sinh bằng GD ghép với số giao dịch hiện có cộng một, phần số có ít nhất ba chữ số. Với sổ mẫu, ghi CHI 500.000đ cho kết quả Đã ghi GD007. Số dư: 2.650.000đ.

Loại khác THU hoặc CHI cho thông báo Lỗi: Loại giao dịch phải là THU hoặc CHI. Số tiền bằng 0, số âm, số thập phân hoặc chữ cho thông báo Lỗi: Số tiền phải là số nguyên dương. Nếu số tiền chi lớn hơn số dư, chương trình in Lỗi: Không đủ tiền trong quỹ: số dư, kèm số dư hiện tại, chẳng hạn 2.650.000đ. Sổ giữ nguyên sau mỗi lỗi. Chi đúng bằng số dư được chấp nhận và đưa số dư về 0đ.

Chức năng 3 – Báo cáo

Chọn 1 để xem tổng thu, tổng chi và số dư. Với dữ liệu mẫu, chương trình in Tổng thu: 1.645.000đ | Tổng chi: 495.000đ | Số dư: 3.150.000đ. Công thức số dư là quỹ đầu ca cộng tổng thu rồi trừ tổng chi.

Chọn 2 để xem tối đa ba khoản chi lớn nhất, theo số tiền giảm dần. Nếu hai khoản chi bằng nhau, khoản đứng trước trong sổ được in trước. Việc xếp hạng giữ nguyên thứ tự sổ. Nếu chưa có khoản chi, chương trình in Chưa có khoản chi nào.

Chức năng 4 – Đo hiệu năng

Người dùng chọn mục 4. Chương trình tạo ba sổ giả lập với 20.000, 40.000 và 80.000 giao dịch. Với mỗi sổ, timeit đo thời gian tính số dư cuối rồi quy đổi sang mili giây cho một lần gọi. Chương trình in thời gian, tỉ lệ thời gian so với cỡ sổ liền trước và số byte của list sổ do sys.getsizeof trả về. Dữ liệu được tạo trước lúc tính giờ.

Chức năng 5 – Thoát

Người dùng chọn mục 5. Chương trình tính số dư hiện tại, in Chốt ca với số dư cùng số tiền và lời chào. Với sổ mẫu, dòng kết quả là Chốt ca với số dư 3.150.000đ. Tạm biệt!

Luồng chương trình

Khởi tạo sổ mẫu rồi hiển thị menu chính. Đọc lựa chọn và hỏi thêm dữ liệu nếu cần. Các hàm trong so_quy.py nhận dữ liệu qua tham số và trả kết quả hoặc báo ValueError. main.py thực hiện việc nhập, in kết quả và hiển thị thông báo lỗi. Khi nhập sai ở menu phụ, chương trình in Lựa chọn không hợp lệ. Khi nhập sai ở menu chính, chương trình in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. Sau mỗi thao tác, chương trình quay lại menu chính cho đến khi chọn thoát.

So sánh hai cách tính số dư từng dòng

Cộng lại từ đầu cho từng dòng. Với dòng thứ i, bắt đầu từ quỹ đầu ca rồi cộng hoặc trừ số tiền của i giao dịch đầu tiên. Với n dòng, số phép cập nhật số dư là 1 + 2 + ... + n = n(n + 1)/2. Thời gian là O(n²). Với 40.000 giao dịch, cách này cần 800.020.000 phép cập nhật.

Duyệt một lượt. Bắt đầu với số dư 2.000.000đ. Mỗi khi gặp THU thì cộng số tiền, gặp CHI thì trừ số tiền. Số dư vừa cập nhật là kết quả của dòng đang xét và là số dư đầu vào của dòng sau. Với n giao dịch, cách này cần n phép cập nhật và chạy trong O(n). Với 40.000 giao dịch, có đúng 40.000 phép cập nhật. Menu in lần lượt từng cặp giao dịch và số dư với O(1) bộ nhớ phụ. Hàm running_balances trả về danh sách n số dư nên tốn O(n) bộ nhớ cho kết quả.

Trên máy chạy bài, cách cộng lại từ đầu mất trung vị 0,3698 giây với 4.000 giao dịch qua ba lần đo. Nhân theo tỉ lệ số phép cập nhật giữa 40.000 và 4.000 giao dịch cho ước tính 36,97 giây với 40.000 giao dịch. Cách duyệt một lượt trên 40.000 giao dịch đo được 3,02 ms cho một lần gọi running_balances, dưới yêu cầu 1 giây. Các số đo chỉ tính việc tạo kết quả số dư, bỏ qua thời gian tạo sổ và in ra màn hình.

Kết quả đo hiệu năng

Phiên bản CPython 3.12.14 trên Windows 64 bit. Chạy bảy đợt đo, mỗi đợt gọi hàm tính số dư cuối mười lần cho mỗi cỡ sổ rồi chia thời gian cho mười. Bảng dùng trung vị của bảy đợt. Tỉ lệ được tính với cỡ sổ liền trước, dựa trên số đo trước khi làm tròn.

n | Tính số dư cuối (ms) | getsizeof list sổ (byte)

20000 | 0,657 | 173016

40000 | 1,297 (gấp 1,98 lần) | 351064 (gấp 2,03 lần)

80000 | 2,696 (gấp 2,08 lần) | 711960 (gấp 2,03 lần)

Khi n tăng gấp đôi, thời gian tính số dư tăng khoảng 1,98 đến 2,08 lần, phù hợp với O(n). Kích thước list ngoài tăng khoảng 2,03 lần ở cả hai bước. List dành trước một số chỗ trống để thêm phần tử, nên dung lượng có thể chênh nhẹ so với tỉ lệ 2.

sys.getsizeof chỉ tính bản thân list sổ và vùng chứa các tham chiếu của list ngoài. Các list con, chuỗi mã, chuỗi loại giao dịch và số nguyên là các đối tượng riêng nên kích thước của chúng nằm ngoài kết quả này.
