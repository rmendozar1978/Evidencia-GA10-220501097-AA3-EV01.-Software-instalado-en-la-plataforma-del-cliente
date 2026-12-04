using System.Runtime.InteropServices;
using Microsoft.Extensions.FileProviders;

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

// Servir archivos estáticos de la plantilla HTML5 Switch ubicada en el directorio padre
var landingRoot = Path.GetFullPath(Path.Combine(app.Environment.ContentRootPath, ".."));
if (Directory.Exists(landingRoot))
{
    var provider = new PhysicalFileProvider(landingRoot);
    app.UseDefaultFiles(new DefaultFilesOptions { FileProvider = provider });
    app.UseStaticFiles(new StaticFileOptions { FileProvider = provider });
}

app.MapGet("/api/salud", () => Results.Ok(new
{
    estado = "ACTIVO",
    plataforma = "WIMA",
    evidencia = "GA10-220501097-AA3-EV01",
    fechaUtc = DateTime.UtcNow.ToString("O")
}));

app.MapGet("/api/servidor", () => Results.Ok(new
{
    sistemaOperativo = RuntimeInformation.OSDescription,
    arquitectura = RuntimeInformation.OSArchitecture.ToString(),
    runtimeDotNet = RuntimeInformation.FrameworkDescription,
    servidorWeb = "ASP.NET Core Kestrel / IIS Integrado",
    baseDatosObjetivo = "Microsoft SQL Server 2022 (WimaLandingDB)"
}));

app.Run();
