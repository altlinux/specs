%define _unpackaged_files_terminate_build 1
%define dotnetver 10.0

Name: dotnet-nuget-dnlib
Version: 4.4.0
Release: alt1

Summary: .NET module/assembly reader/writer library
License: MIT
Group: Development/Other
URL: https://github.com/0xd4d/dnlib
VCS: https://github.com/0xd4d/dnlib

Source0: %name-%version.tar

ExclusiveArch: %_dotnet_archlist

BuildRequires(pre): rpm-macros-dotnet >= 6.0
BuildRequires: /proc
BuildRequires: dotnet-sdk-%dotnetver

%description
dnlib is a library that can read, write and create .NET assemblies and modules.

%prep
%setup

# We are going to use system dotnet runtime.
%__subst 's|<TargetFrameworks\?>[^<]*</TargetFrameworks\?>|<TargetFramework>net%{dotnetver}</TargetFramework>|g' src/*.csproj
%__subst 's|<RuntimeIdentifiers\?>[^<]*</RuntimeIdentifiers\?>||g' src/*.csproj
%__subst '/Microsoft\.SourceLink\.GitHub/d' src/*.csproj
%__subst '/Microsoft\.NETFramework\.ReferenceAssemblies/d' src/dnlib.csproj
%__subst 's|<PropertyGroup>|<PropertyGroup><NoWarn>$(NoWarn);SYSLIB0011;SYSLIB0037;SYSLIB0050;SYSLIB0051</NoWarn>|' src/dnlib.csproj
echo 'global using Lock = dnlib.Threading.Lock;' > src/GlobalUsings.cs

cat << 'EOF' > NuGet.Config
<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <packageSources>
    <clear />
  </packageSources>
</configuration>
EOF

%build
export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=true
export DOTNET_CLI_TELEMETRY_OPTOUT=true
export DOTNET_NOLOGO=true
export DOTNET_NUGET_SIGNATURE_VERIFICATION=false

dotnet pack "src/dnlib.csproj"         \
    --configuration Release            \
    --output bin                       \
    -p:TargetFramework=net%{dotnetver} \
    -p:TreatWarningsAsErrors=false     \
    -p:EnableSourceLink=false

%install
%__mkdir_p %buildroot%_dotnetdir/packages
install -m 0644 bin/dnlib.%version.nupkg %buildroot%_dotnetdir/packages/

%files
%dir %_dotnetdir/packages
%_dotnetdir/packages/dnlib.%version.nupkg
%doc README.md LICENSE.txt

%changelog
* Fri Dec 25 2026 Aleksandr Dovydenkov <asd@altlinux.org> 4.4.0-alt1
- Initial build for ALT Linux.

