from tools import web_search, scrape_url, extract_urls

from agents import (
    planner_chain,
    writer_chain,
    critic_chain,
    reflection_chain
)


def run_pipeline(topic):

    state = {}

    logs = []

    # 1. PLANNER

    logs.append("🧠 Planner Agent analyzing topic...")

    plan = planner_chain.invoke({
        "topic": topic
    })

    state["plan"] = plan

    logs.append("✅ Research plan created")


    # 2. SEARCH

    logs.append("🔎 Search Agent searching web...")

    search_results = web_search.invoke(topic)

    state["search_results"] = search_results

    logs.append("✅ Web search completed")


    # 3. URL EXTRACTION

    logs.append("🔗 Extracting URLs...")

    urls = extract_urls(search_results)

    state["sources"] = urls

    logs.append(f"✅ Found {len(urls)} URLs")


    # 4. READER AGENT

    logs.append("📄 Reader Agent scraping websites...")

    scraped_content = []

    for url in urls[:3]:

        logs.append(f"🌐 Scraping: {url}")

        try:

            content = scrape_url.invoke(url)

            scraped_content.append(content)

            logs.append("✅ Scraping successful")

        except Exception as e:

            logs.append(f"❌ Scraping failed: {str(e)}")


    combined_research = "\n\n".join(scraped_content)

    state["research"] = combined_research

    logs.append("✅ Research collection completed")


    # 5. WRITER AGENT

    logs.append("✍️ Writer Agent generating report...")

    report = writer_chain.invoke({
        "topic": topic,
        "research": combined_research,
        "sources": "\n".join(urls)
    })

    state["report"] = report

    logs.append("✅ Research report generated")


    # 6. CRITIC AGENT

    logs.append("🧐 Critic Agent reviewing report...")

    feedback = critic_chain.invoke({
        "report": report
    })

    state["feedback"] = feedback

    logs.append("✅ Critic review completed")


    # 7. REFLECTION AGENT

    logs.append("🔄 Reflection Agent improving report...")

    improved_report = reflection_chain.invoke({
        "report": report,
        "feedback": feedback
    })

    state["improved_report"] = improved_report

    logs.append("✅ Final report improved")


    # FINAL LOGS

    state["logs"] = logs

    return state