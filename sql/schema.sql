IF OBJECT_ID('integrated_data', 'U') IS NOT NULL
BEGIN
    CREATE TABLE integrated_data (
        id INT IDENTITY(1,1) PRIMARY KEY,
        name NVARCHAR(100) NOT NULL,
        age INT, 
        email NVARCHAR(255),
        source NVARCHAR(50) 
        
    );
END