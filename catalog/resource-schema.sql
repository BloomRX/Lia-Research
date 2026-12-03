BEGIN IMMEDIATE;
CREATE TABLE IF NOT EXISTS runs (
    run INTEGER PRIMARY KEY, operation TEXT NOT NULL, started TEXT NOT NULL, finished TEXT
);
CREATE TABLE IF NOT EXISTS coverage (
    run INTEGER NOT NULL REFERENCES runs, root TEXT NOT NULL, label TEXT NOT NULL,
    profile TEXT NOT NULL, scope TEXT NOT NULL, status TEXT NOT NULL,
    directories INTEGER DEFAULT 0, files_seen INTEGER DEFAULT 0,
    files_indexed INTEGER DEFAULT 0, bytes_indexed INTEGER DEFAULT 0,
    skipped INTEGER DEFAULT 0, seconds REAL, PRIMARY KEY(run, root)
);
CREATE TABLE IF NOT EXISTS scan_gaps (
    run INTEGER NOT NULL REFERENCES runs, root TEXT NOT NULL, path TEXT NOT NULL,
    reason TEXT NOT NULL, PRIMARY KEY(run, root, path, reason)
);
CREATE TABLE IF NOT EXISTS resources (
    id TEXT NOT NULL UNIQUE, kind TEXT NOT NULL
        CHECK(kind IN ('file','package','project','product','component','tool','plugin','reference')),
    name TEXT NOT NULL, category TEXT NOT NULL, subcategory TEXT, description TEXT,
    publisher TEXT, version TEXT, origin TEXT NOT NULL DEFAULT 'unknown', url TEXT,
    format TEXT, dependencies TEXT, compatibility TEXT, compatibility_evidence TEXT,
    size INTEGER, mtime_ns INTEGER, sample_sha256 TEXT, sha256 TEXT,
    acquisition TEXT NOT NULL DEFAULT 'unknown',
    availability TEXT NOT NULL, installation TEXT NOT NULL DEFAULT 'unknown',
    license TEXT, rights_class TEXT NOT NULL DEFAULT 'RESEARCH_ONLY', evidence TEXT,
    verification TEXT NOT NULL, tags TEXT NOT NULL DEFAULT '', path TEXT,
    projects TEXT NOT NULL DEFAULT '', verified TEXT NOT NULL, root TEXT,
    parent_id TEXT, research_id TEXT, last_seen INTEGER, archive_status TEXT,
    details TEXT, active INTEGER NOT NULL DEFAULT 1
);
CREATE INDEX IF NOT EXISTS resources_scope ON resources(root, active, last_seen);
CREATE INDEX IF NOT EXISTS resources_filters ON resources(active, kind, category, availability);
CREATE INDEX IF NOT EXISTS resources_links ON resources(parent_id, active, kind);
CREATE INDEX IF NOT EXISTS resources_name_size ON resources(name COLLATE NOCASE, size, kind) WHERE active=1;
CREATE INDEX IF NOT EXISTS resources_path ON resources(path COLLATE NOCASE, kind) WHERE active=1 AND path IS NOT NULL;
CREATE INDEX IF NOT EXISTS resources_sizes ON resources(size) WHERE kind IN ('file','plugin','package') AND active = 1;
CREATE INDEX IF NOT EXISTS resources_hashes ON resources(size, sample_sha256, sha256)
    WHERE kind IN ('file','plugin','package') AND active = 1;
CREATE TABLE IF NOT EXISTS rights (
    id TEXT NOT NULL REFERENCES resources(id), layer TEXT NOT NULL,
    license TEXT, status TEXT NOT NULL DEFAULT 'pending', commercial TEXT, modify TEXT,
    incorporate TEXT, redistribute TEXT, engine_limit TEXT, ai_training TEXT,
    sharing TEXT, restrictions TEXT, terms_url TEXT, evidence TEXT, checked TEXT,
    PRIMARY KEY(id, layer)
);
CREATE TABLE IF NOT EXISTS resource_aliases (
    alias_id TEXT PRIMARY KEY REFERENCES resources(id),
    canonical_id TEXT NOT NULL REFERENCES resources(id),
    match_method TEXT NOT NULL,
    recorded_run INTEGER NOT NULL REFERENCES runs,
    CHECK(alias_id<>canonical_id)
);
CREATE INDEX IF NOT EXISTS resource_alias_target ON resource_aliases(canonical_id);
CREATE TABLE IF NOT EXISTS changes (
    run INTEGER NOT NULL REFERENCES runs, id TEXT NOT NULL REFERENCES resources(id),
    event TEXT NOT NULL, at TEXT NOT NULL, previous TEXT, current TEXT,
    PRIMARY KEY(run, id, event)
);
CREATE TABLE IF NOT EXISTS metrics (
    run INTEGER NOT NULL REFERENCES runs, name TEXT NOT NULL, value INTEGER NOT NULL,
    PRIMARY KEY(run, name)
);
CREATE VIRTUAL TABLE IF NOT EXISTS resource_search USING fts5(
    name, category, subcategory, tags, description, compatibility, projects,
    content='resources', content_rowid='rowid', tokenize='unicode61 remove_diacritics 2'
);
CREATE TRIGGER IF NOT EXISTS search_insert AFTER INSERT ON resources BEGIN
    INSERT INTO resource_search(rowid,name,category,subcategory,tags,description,compatibility,projects)
    VALUES(new.rowid,new.name,new.category,new.subcategory,new.tags,new.description,new.compatibility,new.projects);
END;
CREATE TRIGGER IF NOT EXISTS search_update AFTER UPDATE OF name,category,subcategory,tags,description,compatibility,projects
ON resources WHEN old.name IS NOT new.name OR old.category IS NOT new.category
 OR old.subcategory IS NOT new.subcategory OR old.tags IS NOT new.tags OR old.description IS NOT new.description
 OR old.compatibility IS NOT new.compatibility OR old.projects IS NOT new.projects BEGIN
    INSERT INTO resource_search(resource_search,rowid,name,category,subcategory,tags,description,compatibility,projects)
    VALUES('delete',old.rowid,old.name,old.category,old.subcategory,old.tags,old.description,old.compatibility,old.projects);
    INSERT INTO resource_search(rowid,name,category,subcategory,tags,description,compatibility,projects)
    VALUES(new.rowid,new.name,new.category,new.subcategory,new.tags,new.description,new.compatibility,new.projects);
END;
CREATE VIEW IF NOT EXISTS catalog AS
SELECT r.*, COALESCE(parent.size, r.size) AS container_bytes
FROM resources r LEFT JOIN resources parent ON parent.id=r.parent_id;
CREATE VIEW IF NOT EXISTS duplicates AS
SELECT size, sha256, count(*) AS paths, (count(*)-1)*size AS redundant_logical_bytes
FROM resources WHERE active=1 AND path IS NOT NULL AND sha256 IS NOT NULL AND size>0
GROUP BY size, sha256 HAVING count(*)>1;
PRAGMA user_version = 3;
COMMIT;
