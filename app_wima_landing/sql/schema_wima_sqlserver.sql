-- ============================================================================
-- Evidencia: GA10-220501097-AA3-EV01 — Software instalado en la plataforma del cliente
-- Motor: Microsoft SQL Server 2022 (Componente M de la pila WIMA)
-- Propósito: Crear base de datos y tabla de registro para la plantilla Switch
-- ============================================================================

IF DB_ID(N'WimaLandingDB') IS NULL
BEGIN
    CREATE DATABASE WimaLandingDB;
END
GO

USE WimaLandingDB;
GO

IF OBJECT_ID(N'dbo.SolicitudesDespliegue', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.SolicitudesDespliegue (
        IdSolicitud       INT IDENTITY(1,1) PRIMARY KEY,
        NombreCompleto    NVARCHAR(120) NOT NULL,
        CorreoElectronico NVARCHAR(160) NOT NULL,
        Plataforma        NVARCHAR(30)  NOT NULL DEFAULT 'WIMA',
        Observacion       NVARCHAR(500) NULL,
        FechaRegistro     DATETIME2(0)  NOT NULL DEFAULT SYSDATETIME()
    );
END
GO

-- Inserción de registro de verificación inicial si la tabla está vacía
IF NOT EXISTS (SELECT 1 FROM dbo.SolicitudesDespliegue)
BEGIN
    INSERT INTO dbo.SolicitudesDespliegue (NombreCompleto, CorreoElectronico, Plataforma, Observacion)
    VALUES (
        N'Ronald Fabián Mendoza Rodríguez',
        N'rmendoza@sena.edu.co',
        N'WIMA',
        N'Despliegue inicial de plantilla HTML5 Switch sobre IIS / Windows.'
    );
END
GO

SELECT TOP 10
    IdSolicitud,
    NombreCompleto,
    CorreoElectronico,
    Plataforma,
    FechaRegistro
FROM dbo.SolicitudesDespliegue
ORDER BY IdSolicitud DESC;
GO
