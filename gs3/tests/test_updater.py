from gs3.updater import latest_release
def test_release_selection_ignores_prerelease(monkeypatch):
 import gs3.updater as u
 class R:
  def __enter__(self):return self
  def __exit__(self,*a):pass
  def read(self):return b'[{"tag_name":"v1.2.0-beta","prerelease":true},{"tag_name":"v1.0.0","draft":false,"prerelease":false}]'
 monkeypatch.setattr(u.urllib.request,'urlopen',lambda *a,**k:R())
 assert latest_release()['tag_name']=='v1.0.0' 