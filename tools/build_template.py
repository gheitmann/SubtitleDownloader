# -*- coding: utf-8 -*-
"""Build the MediaPortal 1.39 package template for Subtitle Downloader 3.2.0.999.

Based on the upstream MPE template Release/SubtitleDownloader.xmp2: keeps the
extension id, payload destinations and file list, updates version/metadata.
Output: packaging/template.xml (index with MpeIndex -> packaging/indexed.xml).
"""
from __future__ import annotations

import os
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "Release", "SubtitleDownloader.xmp2")
OUT_DIR = os.path.join(ROOT, "packaging")
OUT = os.path.join(OUT_DIR, "template.xml")


def set_text(parent, tag, value):
    el = parent.find(tag)
    if el is None:
        el = ET.SubElement(parent, tag)
    el.text = value
    return el


def set_version(vnode, parts):
    for tag, value in zip(("Major", "Minor", "Build", "Revision"), parts):
        set_text(vnode, tag, str(value))


def main():
    tree = ET.parse(SRC)
    root = tree.getroot()
    set_version(root.find("GeneralInfo/Version"), (3, 2, 0, 999))
    gi = root.find("GeneralInfo")
    set_text(gi, "Name", "Subtitle Downloader")
    set_text(gi, "Author", "seco, doskabouter; MediaPortal 1.39 build by gheitmann")
    set_text(gi, "HomePage", "https://github.com/gheitmann/SubtitleDownloader")
    set_text(gi, "ForumPage", "https://forum.team-mediaportal.com/threads/subtitledownloader.71651/")
    set_text(gi, "UpdateUrl", "")
    set_text(gi, "OnlineLocation", "")
    set_text(gi, "ReleaseDate", "2026-12-15T12:00:00")
    set_text(gi, "Location", "")
    set_text(gi, "ExtensionDescription",
             "Subtitle Downloader is the subtitle provider library for the MediaPortal 1.39 plugins "
             "(used by SubCentral and others). It installs SubtitleDownloader.dll 3.2.0 (AnyCPU, single "
             "merged assembly: HtmlAgilityPack and SharpCompress included) to the MediaPortal base "
             "folder, plus an optional OpenSubtitles configuration template. Unofficial MediaPortal 1.39 "
             "build of github.com/Mediaportal-Plugin-Team/subtitledownloader.")
    set_text(gi, "VersionDescription",
             "3.2.0.999: MediaPortal 1.39 build of the upstream 3.2.0 library (net40 target, AnyCPU, "
             "ILMerge of HtmlAgilityPack 1.11.17 and SharpCompress 0.24.0 into SubtitleDownloader.dll, "
             "774,144 B). Runtime tested in x64 and x86 on 1.39 (.NET 4.7.2): assembly 3.2.0.0 loads; "
             "SubtitleDownloaderFactory lists 5 providers (TvSubtitles, Subdl, Podnapisi, OpenSubtitles, "
             "MovieSubtitles); TvSubtitles episode search returns results and SaveSubtitle downloads a "
             "valid .srt (21,326 B). Provider status (external services, unchanged upstream): Subdl and "
             "OpenSubtitles HTTP 403 without credentials/API key, Podnapisi domain no longer resolves, "
             "MovieSubtitles throws ArgumentException on the changed site, TvSubtitles is TV-series only. "
             "Same extension id as upstream; payload: %Base%\\SubtitleDownloader.dll and optional "
             "%Base%\\SubtitleDownloaders\\OpenSubtitlesConfiguration.xml.")
    set_text(gi, "PlatformCompatibility", "AnyCPU")
    os.makedirs(OUT_DIR, exist_ok=True)
    ET.indent(tree, space="  ")
    tree.write(OUT, encoding="utf-8", xml_declaration=True)
    print("template:", OUT, "version 3.2.0.999")


if __name__ == "__main__":
    main()
