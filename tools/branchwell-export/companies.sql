-- One-time move to company accounts (run after migrations/0002_companies.sql). Safe to re-run.
-- Each flat research repo "x" becomes company account "x" with its first project "x/research".
-- The storage key (do_name) stays "x", so nothing is copied.
INSERT OR IGNORE INTO orgs (handle, name, domain, about, created_at)
SELECT name,
  CASE name WHEN 'brightpatchstories' THEN 'Bright Patch Stories' WHEN 'calendarley' THEN 'Calendarley' WHEN 'makeaclip' THEN 'Make a Clip'
    WHEN 'neverwastv' THEN 'Neverwas TV' WHEN 'quillflow' THEN 'Quillflow' WHEN 'rootwardgardens' THEN 'Rootward Gardens'
    WHEN 'fieldofwhy' THEN 'Field of Why' ELSE substr(description, 1, instr(description, ': research') - 1) END,
  substr(description, instr(description, '(') + 1, length(description) - instr(description, '(') - 1),
  NULL, created_at
FROM repos WHERE instr(name, '/') = 0 AND instr(description, ': research (') > 0;

UPDATE repos SET owner = name, do_name = COALESCE(do_name, name), name = name || '/research',
  description = 'Research: the full plan and every public source, summarized in plain words'
WHERE instr(name, '/') = 0 AND name IN (SELECT handle FROM orgs);

-- Companies that have no research page yet. Each gets a starter research project when it is first pushed.
INSERT OR IGNORE INTO orgs (handle, name, domain, about, created_at) VALUES
  ('protomota', 'Protomota', 'protomota.com', NULL, strftime('%s','now') * 1000),
  ('glimmer', 'Glimmer', 'glimmertoday.ai', NULL, strftime('%s','now') * 1000),
  ('graphley', 'Graphley', 'graphley.ai', NULL, strftime('%s','now') * 1000),
  ('opentalon', 'OpenTalon', 'opentalon.ai', NULL, strftime('%s','now') * 1000),
  ('docley', 'Docley', NULL, NULL, strftime('%s','now') * 1000),
  ('branchwell', 'Branchwell', 'branchwell.ai', NULL, strftime('%s','now') * 1000);

-- The import account belongs to every company, so it can start projects under each.
INSERT OR IGNORE INTO org_members (org, account_id, role) SELECT handle, 'acct-branchwell', 'owner' FROM orgs;
