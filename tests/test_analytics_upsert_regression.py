from contextlib import contextmanager
from misharp_hero import repository as repo

def test_analytics_upsert_passes_one_model(monkeypatch):
    rows=[{"metric_date":"2026-12-06","product_no":"123"}]
    calls=[]
    marker=object()
    def make_stmt(model, data, conflict, updates):
        assert model is repo.AnalyticsProductMetric
        assert data is rows
        assert conflict==["metric_date","product_no"]
        assert "views" in updates and "collected_at" in updates
        return marker
    class Engine:
        @contextmanager
        def begin(self):
            yield self
        def execute(self, stmt):
            calls.append(stmt)
    monkeypatch.setattr(repo,"_upsert_stmt",make_stmt)
    monkeypatch.setattr(repo,"get_engine",lambda:Engine())
    assert repo.upsert_analytics_daily(rows)==1
    assert calls==[marker]
