-- Kestrel Mutual (fictional) - the legacy claims extract onboarded in O.
-- Same as the G extract, plus one claim the profiling turned up: C-0301, with no created date.

-- The status code table the claims screens use.
CREATE TABLE STS_CD (
    STS_CD    TEXT PRIMARY KEY,
    STS_DESC  TEXT
);
INSERT INTO STS_CD VALUES ('A', 'Approved');
INSERT INTO STS_CD VALUES ('P', 'Pending');
INSERT INTO STS_CD VALUES ('R', 'Rejected');

-- An older code table the complaints team's report still reads.
CREATE TABLE CMPL_STS_CD (
    STS_CD    TEXT PRIMARY KEY,
    STS_DESC  TEXT
);
INSERT INTO CMPL_STS_CD VALUES ('A', 'Appealed');
INSERT INTO CMPL_STS_CD VALUES ('C', 'Closed');

CREATE TABLE CLM (
    CLM_NO     TEXT PRIMARY KEY,
    POL_NO     TEXT,
    CRT_DT     TEXT,   -- date the claim was created in the system
    SVC_DT     TEXT,
    CLM_AMT    REAL,
    CLM_STS_CD TEXT
);

-- Payments made against claims.
CREATE TABLE PAY (
    PAY_ID  TEXT PRIMARY KEY,
    CLM_NO  TEXT,
    PAY_DT  TEXT,
    PAY_AMT REAL
);

-- Documents each claim needs, and whether they have arrived.
CREATE TABLE DOC (
    CLM_NO   TEXT,
    DOC_TYPE TEXT,
    RCVD_FL  TEXT   -- 'Y' received, 'N' outstanding
);

-- Claims created before the July 2019 system upgrade
INSERT INTO CLM VALUES ('C-0101', 'P-11', '2017-03-02', '2017-02-20',  420.00, 'A');
INSERT INTO CLM VALUES ('C-0102', 'P-12', '2017-11-15', '2017-11-01',  910.00, 'A');
INSERT INTO CLM VALUES ('C-0103', 'P-13', '2018-06-09', '2018-05-30',  275.00, 'A');
INSERT INTO CLM VALUES ('C-0104', 'P-14', '2018-12-01', '2018-11-22', 1300.00, 'A');
INSERT INTO CLM VALUES ('C-0105', 'P-15', '2019-04-18', '2019-04-02',  560.00, 'A');
INSERT INTO CLM VALUES ('C-0106', 'P-16', '2018-02-11', '2018-02-01',  330.00, 'R');

-- Claims created after the upgrade
INSERT INTO CLM VALUES ('C-0201', 'P-21', '2020-08-03', '2020-07-28',  480.00, 'A');
INSERT INTO CLM VALUES ('C-0202', 'P-22', '2022-01-19', '2022-01-10',  700.00, 'A');
INSERT INTO CLM VALUES ('C-0203', 'P-23', '2024-05-07', '2024-04-29',  150.00, 'A');
INSERT INTO CLM VALUES ('C-0204', 'P-24', '2021-03-30', '2021-03-22',  880.00, 'P');
INSERT INTO CLM VALUES ('C-1001', 'P-77', '2026-10-05', '2026-10-02',  640.00, 'A');
INSERT INTO CLM VALUES ('C-1002', 'P-77', '2026-10-17', '2026-10-15', 4200.00, 'A');
INSERT INTO CLM VALUES ('C-1003', 'P-78', '2026-09-24', '2026-09-20',  300.00, 'A');

-- Found during profiling: a claim with no created date
INSERT INTO CLM VALUES ('C-0301', 'P-31', NULL,         '2018-03-10',  510.00, 'A');

INSERT INTO PAY VALUES ('PY-01', 'C-0101', '2017-03-20',  420.00);
INSERT INTO PAY VALUES ('PY-02', 'C-0102', '2017-12-01',  910.00);
INSERT INTO PAY VALUES ('PY-03', 'C-0103', '2018-06-25',  275.00);
INSERT INTO PAY VALUES ('PY-04', 'C-0104', '2018-12-20', 1300.00);
INSERT INTO PAY VALUES ('PY-05', 'C-0105', '2019-05-06',  560.00);
INSERT INTO PAY VALUES ('PY-06', 'C-0204', '2021-05-02',  880.00);

INSERT INTO DOC VALUES ('C-0201', 'Itemised invoice', 'N');
INSERT INTO DOC VALUES ('C-0202', 'Itemised invoice', 'Y');
INSERT INTO DOC VALUES ('C-0202', 'Referral letter',  'N');
INSERT INTO DOC VALUES ('C-0203', 'Itemised invoice', 'N');
INSERT INTO DOC VALUES ('C-1001', 'Itemised invoice', 'N');
INSERT INTO DOC VALUES ('C-1002', 'Itemised invoice', 'Y');
INSERT INTO DOC VALUES ('C-1002', 'Specialist report', 'N');
INSERT INTO DOC VALUES ('C-1003', 'Itemised invoice', 'N');
