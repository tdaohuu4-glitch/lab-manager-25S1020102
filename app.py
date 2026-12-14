
MUC_PHAT = 3000

thiet_bi = [
    {"ma": "TB01", "ten": "Máy chiếu", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB02", "ten": "Arduino Kit", "nguoi_muon": None, "so_ngay": 0},
    {"ma": "TB03", "ten": "Webcam", "nguoi_muon": None, "so_ngay": 0},
]


def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    """
    Chuc nang muon thiet bi:
    - Kiem tra ma thiet bi.
    - Kiem tra tinh trang dang muon.
    - Luu ma sinh vien va so ngay muon.
    - Tra ve True hoac False.
    """
    for tb in thiet_bi:
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:
            if tb["nguoi_muon"] is not None:
                return False

            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay
            return True

    return False


def xem_dang_muon():
    pass


def tra_thiet_bi(ma_tb, so_ngay_giu):
    pass


if __name__ == "__main__":
    print("Quản lý thiết bị phòng Lab")
