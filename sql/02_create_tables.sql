USE PlacementAnalyticsDB;
GO

/*==========================
  PRIMARY KEYS
==========================*/

ALTER TABLE Candidates
ADD CONSTRAINT PK_Candidates
PRIMARY KEY (CandidateId);

ALTER TABLE JobOpenings
ADD CONSTRAINT PK_JobOpenings
PRIMARY KEY (JobOpeningId);

ALTER TABLE Applications
ADD CONSTRAINT PK_Applications
PRIMARY KEY (ApplicationId);

ALTER TABLE Interviews
ADD CONSTRAINT PK_Interviews
PRIMARY KEY (InterviewId);

ALTER TABLE Enrolments
ADD CONSTRAINT PK_Enrolments
PRIMARY KEY (EnrolmentID);

GO

/*==========================
  FOREIGN KEYS
==========================*/

ALTER TABLE Applications
ADD CONSTRAINT FK_Applications_Candidates
FOREIGN KEY (CandidateId)
REFERENCES Candidates(CandidateId);

ALTER TABLE Applications
ADD CONSTRAINT FK_Applications_JobOpenings
FOREIGN KEY (JobOpeningId)
REFERENCES JobOpenings(JobOpeningId);

ALTER TABLE Interviews
ADD CONSTRAINT FK_Interviews_Applications
FOREIGN KEY (ApplicationId)
REFERENCES Applications(ApplicationId);

ALTER TABLE Interviews
ADD CONSTRAINT FK_Interviews_Candidates
FOREIGN KEY (CandidateId)
REFERENCES Candidates(CandidateId);

ALTER TABLE Interviews
ADD CONSTRAINT FK_Interviews_JobOpenings
FOREIGN KEY (JobOpeningId)
REFERENCES JobOpenings(JobOpeningId);

GO

/*==========================
  INDEXES
==========================*/

CREATE INDEX IX_Applications_CandidateId
ON Applications(CandidateId);

CREATE INDEX IX_Applications_JobOpeningId
ON Applications(JobOpeningId);

CREATE INDEX IX_Interviews_CandidateId
ON Interviews(CandidateId);

CREATE INDEX IX_Interviews_ApplicationId
ON Interviews(ApplicationId);

CREATE INDEX IX_Interviews_JobOpeningId
ON Interviews(JobOpeningId);

GO