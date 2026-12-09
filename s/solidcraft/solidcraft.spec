%define _unpackaged_files_terminate_build 1
%define rust_debug "line-tables-only"

Name: solidcraft
Version: 0.58.3
Release: alt1

Summary: Open-source, independent parametric 3D CAD
License: MIT OR Apache-2.0
Group: Graphics
Url: https://docs.solidcraft.io/
Vcs: https://github.com/bherbruck/solidcraft

Source0: %name-%version.tar
Source1: %name-alt-vendor.tar

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust
BuildRequires: gcc
BuildRequires: libdbus-devel

# i586: a 32-bit rustc cannot compile the two biggest crates, cadmpeg-ir and
# solidcore-kernel: they need more than the ~4 GB of address space a 32-bit
# process has (rustc-LLVM ERROR: out of memory), at any codegen settings:
# opt-level 1 and 0, no LTO, one codegen unit, no debuginfo and -Zfewer-names
# were all tried on the build host (cadmpeg-ir alone peaked at 3.6 GB RSS and
# still died). The rest of the workspace builds with the profile overrides
# below. Return i586 when cadmpeg-ir compiles in a 32-bit address space.
ExcludeArch: %ix86

# The 32-bit rustc runs out of address space with the release profile's
# opt-level 3, thin LTO and 16 codegen units, so on 32-bit x86 build lighter:
# the rust_prep macro writes these into .cargo/config.toml, and config
# profiles override the workspace Cargo.toml's.
%ifarch %ix86
%define rust_opt_level 1
%define rust_codegen_units 1
%define rust_lto "off"
%endif

Requires: libX11
Requires: libxcb
Requires: libXcursor
Requires: libXi
Requires: libxkbcommon
Requires: libxkbcommon-x11
Requires: libwayland-client
Requires: libEGL
Requires: shared-mime-info

%description
Sketches with a constraint solver, a parametric feature timeline, components
and joints, sheet metal; STEP, IGES, 3MF, STL and OBJ. Includes solidcraft-cli,
a headless command runner and MCP server for AI agents.

%prep
%setup
%setup -a1
cp alt-vendor/vendor_source.toml "alt-vendor/vendor_source_$(basename "$PWD").toml"
%rust_prep -v alt-vendor

%build
cargo build --release --locked --offline -p solidcraft -p solidcraft-cli

%install
APP_ID=io.tangencylabs.solidcraft
install -Dm755 target/release/solidcraft %buildroot%_bindir/solidcraft
install -Dm755 target/release/solidcraft-cli-bundle %buildroot%_bindir/solidcraft-cli
install -Dm644 assets/platforms/linux/$APP_ID.desktop %buildroot%_desktopdir/$APP_ID.desktop
install -Dm644 assets/platforms/linux/$APP_ID.workshop-links.desktop %buildroot%_desktopdir/$APP_ID.workshop-links.desktop
install -Dm644 assets/platforms/linux/$APP_ID.mime.xml %buildroot/usr/share/mime/packages/$APP_ID.xml
mkdir -p %buildroot/usr/share/metainfo
sed -e "s/@VERSION@/%version/g" -e "s/@DATE@/$(date -u +%%F)/g" \
    assets/platforms/linux/$APP_ID.metainfo.xml.in \
    > %buildroot/usr/share/metainfo/$APP_ID.metainfo.xml
# Distro policy: updates come from the Sisyphus repository, the app must not
# register its MCP server into installed AI clients on its own, and nothing
# is sent to the vendor: no telemetry, no crash/problem reports, no EasyPrint
# (Printables upload), no donate/Discord buttons.
install -Dm644 /dev/null %buildroot%_sysconfdir/solidcraft/policy.json
echo '{"CheckForUpdates": 0, "ConnectAiApps": 0, "UsageStatistics": 0, "AllowCrashReports": 0, "AllowProblemReports": 0, "AllowEasyPrint": 0, "ShowDonateButton": 0, "ShowDiscordButton": 0}' > %buildroot%_sysconfdir/solidcraft/policy.json
for s in 16 24 32 48 64 128 256 512; do
    install -Dm644 assets/icons/app/linux/exports/hicolor/${s}x${s}/apps/$APP_ID.png \
        %buildroot%_iconsdir/hicolor/${s}x${s}/apps/$APP_ID.png
    for m in assembly drawing drawing-template part; do
        install -Dm644 assets/icons/documents/linux/exports/hicolor/${s}x${s}/mimetypes/$APP_ID.$m.png \
            %buildroot%_iconsdir/hicolor/${s}x${s}/mimetypes/$APP_ID.$m.png
    done
done

%files
%_bindir/solidcraft
%_bindir/solidcraft-cli
%_desktopdir/io.tangencylabs.solidcraft.desktop
%_desktopdir/io.tangencylabs.solidcraft.workshop-links.desktop
/usr/share/mime/packages/io.tangencylabs.solidcraft.xml
/usr/share/metainfo/io.tangencylabs.solidcraft.metainfo.xml
%_iconsdir/hicolor/16x16/apps/io.tangencylabs.solidcraft.png
%_iconsdir/hicolor/16x16/mimetypes/io.tangencylabs.solidcraft.assembly.png
%_iconsdir/hicolor/16x16/mimetypes/io.tangencylabs.solidcraft.drawing.png
%_iconsdir/hicolor/16x16/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
%_iconsdir/hicolor/16x16/mimetypes/io.tangencylabs.solidcraft.part.png
%_iconsdir/hicolor/24x24/apps/io.tangencylabs.solidcraft.png
%_iconsdir/hicolor/24x24/mimetypes/io.tangencylabs.solidcraft.assembly.png
%_iconsdir/hicolor/24x24/mimetypes/io.tangencylabs.solidcraft.drawing.png
%_iconsdir/hicolor/24x24/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
%_iconsdir/hicolor/24x24/mimetypes/io.tangencylabs.solidcraft.part.png
%_iconsdir/hicolor/32x32/apps/io.tangencylabs.solidcraft.png
%_iconsdir/hicolor/32x32/mimetypes/io.tangencylabs.solidcraft.assembly.png
%_iconsdir/hicolor/32x32/mimetypes/io.tangencylabs.solidcraft.drawing.png
%_iconsdir/hicolor/32x32/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
%_iconsdir/hicolor/32x32/mimetypes/io.tangencylabs.solidcraft.part.png
%_iconsdir/hicolor/48x48/apps/io.tangencylabs.solidcraft.png
%_iconsdir/hicolor/48x48/mimetypes/io.tangencylabs.solidcraft.assembly.png
%_iconsdir/hicolor/48x48/mimetypes/io.tangencylabs.solidcraft.drawing.png
%_iconsdir/hicolor/48x48/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
%_iconsdir/hicolor/48x48/mimetypes/io.tangencylabs.solidcraft.part.png
%_iconsdir/hicolor/64x64/apps/io.tangencylabs.solidcraft.png
%_iconsdir/hicolor/64x64/mimetypes/io.tangencylabs.solidcraft.assembly.png
%_iconsdir/hicolor/64x64/mimetypes/io.tangencylabs.solidcraft.drawing.png
%_iconsdir/hicolor/64x64/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
%_iconsdir/hicolor/64x64/mimetypes/io.tangencylabs.solidcraft.part.png
%_iconsdir/hicolor/128x128/apps/io.tangencylabs.solidcraft.png
%_iconsdir/hicolor/128x128/mimetypes/io.tangencylabs.solidcraft.assembly.png
%_iconsdir/hicolor/128x128/mimetypes/io.tangencylabs.solidcraft.drawing.png
%_iconsdir/hicolor/128x128/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
%_iconsdir/hicolor/128x128/mimetypes/io.tangencylabs.solidcraft.part.png
%_iconsdir/hicolor/256x256/apps/io.tangencylabs.solidcraft.png
%_iconsdir/hicolor/256x256/mimetypes/io.tangencylabs.solidcraft.assembly.png
%_iconsdir/hicolor/256x256/mimetypes/io.tangencylabs.solidcraft.drawing.png
%_iconsdir/hicolor/256x256/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
%_iconsdir/hicolor/256x256/mimetypes/io.tangencylabs.solidcraft.part.png
%_iconsdir/hicolor/512x512/apps/io.tangencylabs.solidcraft.png
%_iconsdir/hicolor/512x512/mimetypes/io.tangencylabs.solidcraft.assembly.png
%_iconsdir/hicolor/512x512/mimetypes/io.tangencylabs.solidcraft.drawing.png
%_iconsdir/hicolor/512x512/mimetypes/io.tangencylabs.solidcraft.drawing-template.png
%_iconsdir/hicolor/512x512/mimetypes/io.tangencylabs.solidcraft.part.png
%dir %_sysconfdir/solidcraft
%config(noreplace) %_sysconfdir/solidcraft/policy.json
%doc README.md LICENSE-MIT LICENSE-APACHE NOTICE THIRD-PARTY-LICENSES.txt

%changelog
* Wed Dec 09 2026 Andrey Kovalev <ded@altlinux.org> 0.58.3-alt1
- Initial build for ALT Sisyphus.
- Excluded i586 (ExcludeArch): a 32-bit rustc cannot compile cadmpeg-ir
  and solidcore-kernel, they need more than the ~4 GB of address space
  a 32-bit process has, at any codegen settings; the rest of the
  workspace builds on 32-bit x86 with the rust profile overrides in the
  spec (opt-level 1, no LTO, one codegen unit).
- Shipped /etc/solidcraft/policy.json: update checks are off (updates
  come from the Sisyphus repository), the app does not register its
  MCP server into installed AI clients on its own, usage telemetry,
  crash and problem reports, EasyPrint and the vendor's donate and
  Discord buttons are turned off.

