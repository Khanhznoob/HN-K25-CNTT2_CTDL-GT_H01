"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("DG-111")
    q.enqueue("DG-222")

    assert q.roi_hang("DG-222") is True
    assert q.to_list() == ["DG-111"]
    assert q.size() == 1
    assert q.tail is q.head
    q.enqueue("DG-333")
    assert q.to_list() == ["DG-111", "DG-333"]


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("DG-111")
    q.enqueue("DG-222")

    assert q.roi_hang("DG-111") is True
    assert q.to_list() == ["DG-222"]
    assert q.size() == 1
    assert q.peek() == "DG-222"
    assert q.head is q.tail