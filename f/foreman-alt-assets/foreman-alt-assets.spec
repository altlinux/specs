%define foreman_version 3.19.1
%define foreman_release alt2
%define foreman_evr     %foreman_version-%foreman_release

%define foreman_public_root    %_datadir/foreman
%define foreman_public_dir     %foreman_public_root/public.d
%define candidate_name         %name-%version
%define candidate_dir          %foreman_public_dir/%candidate_name
%define alternatives_name      %name-public
%define foreman_locale_dir     %_libexecdir/foreman/locale

Name:          foreman-alt-assets
Version:       3.19.1
Release:       alt2
Summary:       ALT Linux branding and frontend assets for Foreman
License:       MIT
Group:         System/Servers
BuildArch:     noarch

Source0:       %name-public-%version.tar.xz
Source1:       %name.alternatives
Source2:       foreman_alt_assets-en.po
Source3:       foreman_alt_assets-ru.po

BuildRequires(pre): rpm-macros-alternatives
BuildRequires: gettext-tools
Requires:      foreman = %foreman_version
##Requires:      foreman = %foreman_evr
Requires(pre): alternatives >= 0:0.2.0-alt0.12

# Source0 deliberately contains relative links to objects from the exact
# required Foreman package. Do not generate per-target file dependencies.
AutoReq:       nosymlinks

%description
ALT Linux branded Sprockets assets and gettext branding catalogs for Foreman.

The package installs a versioned alternatives candidate. Its assets/ tree is
built from Foreman's .public/assets after applying ALT branding. Files that are
byte-identical to the exact required Foreman build are represented by relative
symlinks to the stock /usr/share/foreman/assets tree. Changed assets and the
Sprockets manifest remain physical files. Historical javascripts/, stylesheets/,
fonts/ and images/ entry points are generated from that branded assets tree.
Unchanged webpack and top-level static files are reused through relative links.

The package also installs the independent foreman_alt_assets gettext domain.
The source PO catalogs are compiled to MO and installed into Foreman's locale
tree. The Foreman package registers this domain and uses it only for the
header brand string.

%prep
%setup -c -T
tar -xf %SOURCE0

test -d public/assets
for d in javascripts stylesheets fonts images; do
    test -d "public/$d"
done

test -L public/webpack
test "$(readlink public/webpack)" = "../../webpack"

for f in 404.html 422.html 500.html robots.txt; do
    test -L "public/$f"
    test "$(readlink "public/$f")" = "../../$f"
done

test -n "$(find public/assets -maxdepth 1 -type f -name '.sprockets-manifest-*.json' -print -quit)"

# Deduplicated assets may be dangling in the build tree; their targets are
# supplied by the exact required foreman package at runtime.
find public/assets -type l -print | while IFS= read -r l; do
    target="$(readlink "$l")"
    case "$target" in
        /*) echo "ERROR: absolute asset symlink: $l -> $target" >&2; exit 1 ;;
    esac
done

test ! -e public/public
test ! -L public/public

find public -type l -print | while IFS= read -r l; do
    target="$(readlink "$l")"
    case "$target" in
        /*)
            echo "ERROR: absolute symlink in Source0: $l -> $target" >&2
            exit 1
            ;;
    esac
done

# Install source catalogs into the build tree; they are compiled in %build.
install -Dpm0644 %SOURCE2 locale/en/foreman_alt_assets.po
install -Dpm0644 %SOURCE3 locale/ru/foreman_alt_assets.po

%build
# Source0 is prepared before RPM build from Foreman's generated .public tree.

for lang in en ru; do
    install -d "locale/$lang/LC_MESSAGES"
    msgfmt --check --check-header \
        -o "locale/$lang/LC_MESSAGES/foreman_alt_assets.mo" \
        "locale/$lang/foreman_alt_assets.po"
done

%install
install -d %buildroot%candidate_dir
cp -a public/. %buildroot%candidate_dir/

# Shared plugin public tree remains owned/populated outside this package.
ln -s ../../public %buildroot%candidate_dir/public

# Keep the gettext domain separate from Foreman's stock "foreman" domain.
for lang in en ru; do
    install -Dpm0644 \
        "locale/$lang/LC_MESSAGES/foreman_alt_assets.mo" \
        "%buildroot%foreman_locale_dir/$lang/LC_MESSAGES/foreman_alt_assets.mo"
done

install -Dpm0644 %SOURCE1 %buildroot%_altdir/%alternatives_name

%check
test -d %buildroot%candidate_dir/assets
for d in javascripts stylesheets fonts images; do
    test -d %buildroot%candidate_dir/$d
done

test -L %buildroot%candidate_dir/webpack
test "$(readlink %buildroot%candidate_dir/webpack)" = "../../webpack"

test -L %buildroot%candidate_dir/public
test "$(readlink %buildroot%candidate_dir/public)" = "../../public"

for f in 404.html 422.html 500.html robots.txt; do
    test -L "%buildroot%candidate_dir/$f"
    test "$(readlink "%buildroot%candidate_dir/$f")" = "../../$f"
done

for lang in en ru; do
    test -s "%buildroot%foreman_locale_dir/$lang/LC_MESSAGES/foreman_alt_assets.mo"
done

find %buildroot%candidate_dir -type l -print | while IFS= read -r l; do
    target="$(readlink "$l")"
    case "$target" in
        /*)
            echo "ERROR: absolute symlink in buildroot: $l -> $target" >&2
            exit 1
            ;;
    esac
done

# alternatives-0.5.x: generic-link candidate weight
awk 'NF == 3 && $1 == "/usr/share/foreman/public.d/current" && \
     $2 == "/usr/share/foreman/public.d/%candidate_name" && $3 == "50" { ok=1 } \
     END { exit !ok }' %buildroot%_altdir/%alternatives_name

%post
%_bindir/alternatives-update || :

%postun
%_bindir/alternatives-update || :

%files
%candidate_dir
%_altdir/%alternatives_name
%foreman_locale_dir/en/LC_MESSAGES/foreman_alt_assets.mo
%foreman_locale_dir/ru/LC_MESSAGES/foreman_alt_assets.mo

%changelog
* Mon Nov 23 2026 Pavel Vasenkov <pav@altlinux.org> 3.19.1-alt2
- Add separate gettext domain for ALT branding.
- Ship English and Russian branding catalogs.
- Add public dedublicate script

* Thu Sep 10 2026 Pavel Vasenkov <pav@altlinux.org> 3.19.1-alt1
- Initial commit for build to Sisyphus
