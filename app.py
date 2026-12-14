MUC_PHAT = 9000

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]
def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    if not ma_sv or so_ngay <= 0:
        return False

    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is not None:
                return False
            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay
            return True
    return False
def xem_dang_muon():
    danh_sach_muon = [tb for tb in thiet_bi if tb["nguoi_muon"] is not None]
    if not danh_sach_muon:
        print("Hiện không có thiết bị nào đang được mượn.")
        return 0

    for tb in danh_sach_muon:
        print(
            f"{tb['ma']} | {tb['ten']} | Người mượn: {tb['nguoi_muon']} | Số ngày: {tb['so_ngay']}"
        )
    return len(danh_sach_muon)
def tra_thiet_bi(ma_tb, so_ngay_giu):
    if so_ngay_giu < 0:
        return None

    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is None:
                return None
            so_ngay_muon = tb["so_ngay"]
            tien_phat = max(0, so_ngay_giu - so_ngay_muon) * MUC_PHAT
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0
            return tien_phat
    return None
if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")