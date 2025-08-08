 a communication  tracking system by capturing metadata and 
atachments from Gmail and storing them for analysis and compliance. 
Requirements 
1. Data extraction 
 Extract: 
o emailId (sender) 
o body (email text content) 
o cc (carbon copy recipients) 
o subject 
o Attachments (can be mul ple). 
2. Data storage 
 Metadata: Store in a SQL Server table: 
id, emailid, body, cc, subject,  
a achment_extracted1, a achment_extracted2,  
a achment_link1, a achment_link2 
Where: 
o a achment_extractedX = extracted content from the a achment file (e.g., PDF text, 
CSV content). 
o a achment_linkX = link/URL of the file stored in S3. 
 A achments: 
o Store raw files in an S3 bucket. 
o Save the S3 file link in the a achment_linkX columns. 
o Extract a achment content and store in the corresponding a achment_extractedX 
columns. 
3. Incremental load 
 Pipeline should only load new emails since the last run. 
4. Other considera ons 
 Handle mul ple a achments per email. 
 Ensure error handling for: 
o Gmail connec on 
o S3 upload failures. 
o SQL Server inser on failures. 
 Implement logging and monitoring for audi ng and troubleshoo ng.