"""The eight looks of visual v4. A film gets one of them from variety/rotation.py; the module named here draws it.

module None ('drawn') = the formats that already existed: diagrams, code and tables only.
tone 'either' fits next to a light and next to a dark film. lead = what carries the picture."""

def _s(key, title, tone, lead, best_for, kinds=('long', 'short', 'reel'), module=True, ceo=True):
    return dict(title=title, module=f'v4_{key}' if module else None, tone=tone, lead=lead, kinds=kinds, best_for=best_for,
                music=(f'{key}_a', f'{key}_b'), ceo=ceo)

STYLES = {
    'documentary': _s('documentary', 'Documentary', 'dark', 'pictures', ('asset management', 'asset', 'risk', 'operations', 'maintenance', 'reliability')),
    'editorial':   _s('editorial', 'Editorial', 'light', 'pictures', ('ceo', 'cost', 'governance', 'budget', 'decision', 'licence')),
    'people':      _s('people', 'People at work', 'light', 'pictures', ('change', 'training', 'support', 'testing with users', 'user', 'adoption')),
    'city':        _s('city', 'City', 'dark', 'pictures', ('opening', 'large programme', 'service', 'programme', 'go live')),
    'archive':     _s('archive', 'Archive', 'light', 'drawings', ('ibm i', 'mainframe', 'migration', 'modernisation', 'legacy', 'upgrade')),
    'map':         _s('map', 'Map', 'dark', 'drawings', ('data', 'integration', 'many sites', 'interface', 'api', 'network')),
    'big_words':   _s('big_words', 'Big words', 'dark', 'drawings', ('reel',), kinds=('reel',), ceo=False),        # never for a film for CEOs
    'drawn':       _s('drawn', 'Drawn', 'either', 'drawings', ('diagram', 'code', 'table', 'sql', 'script'), module=False),
}
