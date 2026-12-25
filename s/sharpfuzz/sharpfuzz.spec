%define _unpackaged_files_terminate_build 1
%define dotnetver 10.0

Name: sharpfuzz
Version: 2.2.0
Release: alt1

Summary: AFL-based fuzz testing for .NET
License: MIT
Group: Development/Other
URL: https://github.com/Metalnem/sharpfuzz
VCS: https://github.com/Metalnem/sharpfuzz

Source0: %name-%version.tar

ExclusiveArch: %_dotnet_archlist

Requires: dotnet-runtime-%dotnetver
BuildRequires(pre): rpm-macros-dotnet >= 6.0
BuildRequires: /proc
BuildRequires: dotnet-sdk-%dotnetver
BuildRequires: dotnet-nuget-dnlib

%description
SharpFuzz is a tool that brings the power of afl-fuzz to .NET platform.

%prep
%setup

# We are going to use system dotnet runtime.
%__subst 's|<TargetFrameworks\?>[^<]*</TargetFrameworks\?>|<TargetFramework>net%{dotnetver}</TargetFramework>|g' src/*/*.csproj
%__subst 's|<RuntimeIdentifiers\?>[^<]*</RuntimeIdentifiers\?>||g' src/*/*.csproj
%__subst '/Microsoft\.SourceLink\.GitHub/d' src/*/*.csproj
%__subst '/System\.Memory/d' src/*/*.csproj

%build
export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=true
export DOTNET_CLI_TELEMETRY_OPTOUT=true
export DOTNET_NOLOGO=true
export DOTNET_NUGET_SIGNATURE_VERIFICATION=false
export NUGET_PACKAGES=$(pwd)/.nuget_cache
csproj_path="src/SharpFuzz.CommandLine/SharpFuzz.CommandLine.csproj"

dotnet restore "$csproj_path"  \
    -p:PackAsTool=false        \
    -p:RuntimeIdentifiers=""   \
    -p:SelfContained=false     \
    --source %_dotnetdir/packages

dotnet publish "$csproj_path"  \
    -p:PackAsTool=false        \
    -p:RuntimeIdentifiers=""   \
    --framework "net%dotnetver"\
    --configuration Release	   \
    --no-restore               \
    --self-contained false     \
    --output bin

%install
%__mkdir_p %buildroot%_dotnetdir/tools/%name
%__mkdir_p %buildroot%_bindir

cp -a bin/* %buildroot%_dotnetdir/tools/%name/
chmod 0755 %buildroot%_dotnetdir/tools/%name/SharpFuzz.CommandLine
ln -s %_dotnetdir/tools/%name/SharpFuzz.CommandLine %buildroot%_bindir/%name

%files
%dir %_dotnetdir/tools
%_dotnetdir/tools/%name
%_bindir/%name
%doc docs/* README.md LICENSE

%changelog
* Fri Dec 25 2026 Aleksandr Dovydenkov <asd@altlinux.org> 2.2.0-alt1
- Initial build for ALT Linux.

