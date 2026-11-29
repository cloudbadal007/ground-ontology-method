-- Kestrel Mutual (fictional) - a slice of the legacy claims database.
-- Column names are kept as cryptic as the real thing usually is.

CREATE TABLE MBR (
    MBR_ID     TEXT PRIMARY KEY,
    MBR_NM     TEXT
);

CREATE TABLE POL (
    POL_NO     TEXT PRIMARY KEY,
    MBR_ID     TEXT REFERENCES MBR(MBR_ID),
    EFF_DT     TEXT,   -- policy start date
    END_DT     TEXT    -- policy end date
);

CREATE TABLE CLM (
    CLM_NO     TEXT PRIMARY KEY,
    POL_NO     TEXT REFERENCES POL(POL_NO),
    SVC_DT     TEXT,   -- date the service was provided
    CLM_AMT    REAL,
    CLM_STS_CD TEXT    -- status code: deliberately not mapped in the quickstart
);

INSERT INTO MBR VALUES ('M01', 'A. Rao');
INSERT INTO MBR VALUES ('M02', 'J. Smith');

INSERT INTO POL VALUES ('P-77', 'M01', '2025-01-01', '2026-12-31');
INSERT INTO POL VALUES ('P-78', 'M02', '2024-01-01', '2025-12-31');

INSERT INTO CLM VALUES ('C-1001', 'P-77', '2026-10-02',  640.00, 'A');
INSERT INTO CLM VALUES ('C-1002', 'P-77', '2026-10-15', 4200.00, 'A');
INSERT INTO CLM VALUES ('C-1003', 'P-78', '2026-09-20',  300.00, 'A');
