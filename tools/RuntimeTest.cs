using System;
using System.Collections.Generic;
using System.IO;
using System.Net;
using SubtitleDownloader.Core;

class RuntimeTest
{
    static int Main(string[] args)
    {
        ServicePointManager.SecurityProtocol = (SecurityProtocolType)3072 | (SecurityProtocolType)12288 | (SecurityProtocolType)768;
        string arch = IntPtr.Size == 8 ? "x64" : "x86";
        Console.WriteLine("arch=" + arch + " assembly=" + typeof(SubtitleDownloaderFactory).Assembly.GetName().Version
            + " file=" + typeof(SubtitleDownloaderFactory).Assembly.Location);
        List<string> names = SubtitleDownloaderFactory.GetSubtitleDownloaderNames();
        Console.WriteLine("providers(" + names.Count + ")=" + string.Join(",", names.ToArray()));
        int withResults = 0, emptyOrError = 0;
        foreach (string name in names)
        {
            ISubtitleDownloader d = SubtitleDownloaderFactory.GetSubtitleDownloader(name);
            d.SearchTimeout = 20;
            List<Subtitle> subs = null;
            try
            {
                var q = new SearchQuery("The Matrix");
                q.Year = 1999;
                subs = d.SearchSubtitles(q);
            }
            catch (NotSupportedException)
            {
                Console.WriteLine("provider " + name + ": movie search not supported (TV series provider), trying episode query 'Lost' S1E1");
                try
                {
                    subs = d.SearchSubtitles(new EpisodeSearchQuery("Lost", 1, 1));
                }
                catch (Exception ex2)
                {
                    emptyOrError++;
                    Console.WriteLine("provider " + name + ": episode ERROR " + ex2.GetType().Name + ": " + ex2.Message);
                    continue;
                }
            }
            catch (Exception ex)
            {
                emptyOrError++;
                string stack = (ex.StackTrace ?? "").Split('\n')[0].Trim();
                if (stack.Length > 140) stack = stack.Substring(0, 140);
                Console.WriteLine("provider " + name + ": ERROR " + ex.GetType().Name + ": " + ex.Message + " @ " + stack);
                continue;
            }
            int count = subs == null ? 0 : subs.Count;
            Console.WriteLine("provider " + name + ": " + count + " result(s)");
            if (count > 0)
            {
                withResults++;
                Subtitle s = subs[0];
                Console.WriteLine("  first: id=" + s.Id + " | file=" + s.FileName + " | program=" + s.ProgramName + " | lang=" + s.LanguageCode);
                if (args.Length > 0)
                {
                    try
                    {
                        List<FileInfo> files = d.SaveSubtitle(s);
                        if (files != null && files.Count > 0)
                        {
                            long size = files[0].Exists ? files[0].Length : -1;
                            Console.WriteLine("  saved: " + files[0].FullName + " (" + size + " bytes)");
                        }
                        else
                        {
                            Console.WriteLine("  saved: none returned");
                        }
                    }
                    catch (Exception ex3)
                    {
                        Console.WriteLine("  save error: " + ex3.GetType().Name + ": " + ex3.Message);
                    }
                }
            }
            else
            {
                emptyOrError++;
            }
        }
        Console.WriteLine("summary: with results=" + withResults + ", empty/errors=" + emptyOrError);
        return 0;
    }
}
