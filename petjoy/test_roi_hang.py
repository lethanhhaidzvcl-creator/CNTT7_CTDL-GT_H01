"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục petjoy: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""

from hang_doi import LinkedQueue


def test_roi_thu_cung_cuoi_hang():
    q = LinkedQueue()

    q.enqueue("PJ-111")
    q.enqueue("PJ-222")
    q.enqueue("PJ-333")

    assert q.roi_hang("PJ-333") == True
    assert q.to_list() == ["PJ-111", "PJ-222"]
    assert q.size() == 2


def test_roi_thu_cung_dau_hang():
    q = LinkedQueue()

    q.enqueue("PJ-111")
    q.enqueue("PJ-222")
    q.enqueue("PJ-333")

    assert q.roi_hang("PJ-111") == True
    assert q.to_list() == ["PJ-222", "PJ-333"]
    assert q.size() == 2

