#!/usr/bin/env python3
"""
Firecrawl Hotspot News Auto-Writer
使用 Firecrawl 抓取热点新闻，AI 生成文章
"""

import os
import json
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

# Firecrawl SDK
from firecrawl import FirecrawlApp

# 其他依赖
import requests
from docx import Document

class HotspotWriter:
    """热点文章自动生成器"""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        初始化 Firecrawl
        
        Args:
            api_key: Firecrawl API Key（可选，可从环境变量读取）
        """
        self.api_key = api_key or os.getenv("FIRECRAWL_API_KEY")
        if not self.api_key:
            raise ValueError("需要 FIRECRAWL_API_KEY")
        
        self.app = FirecrawlApp(api_key=self.api_key)
        self.output_dir = Path("output")
        self.output_dir.mkdir(exist_ok=True)
    
    def scrape_url(self, url: str) -> Dict:
        """
        使用 Firecrawl 抓取单个 URL
        
        Args:
            url: 要抓取的网页 URL
        
        Returns:
            抓取结果（markdown 格式）
        """
        print(f"[Firecrawl] 抓取: {url}")
        
        result = self.app.scrape_url(url, params={
            'formats': ['markdown', 'html']
        })
        
        return result
    
    def search_trends(self, query: str = "今日热点新闻") -> List[Dict]:
        """
        使用 Firecrawl 搜索热点
        
        Args:
            query: 搜索关键词
        
        Returns:
            搜索结果列表
        """
        print(f"[Firecrawl] 搜索: {query}")
        
        # Firecrawl 的搜索功能
        # 注意：这里需要确认 Firecrawl 是否支持搜索
        # 如果不支持，可以用传统搜索 API
        
        # 临时方案：使用已知热点网站
        trend_sources = [
            "https://s.weibo.com/top/summary",  # 微博热搜
            "https://www.toutiao.com/",  # 今日头条
        ]
        
        results = []
        for source in trend_sources:
            try:
                scraped = self.scrape_url(source)
                if scraped:
                    results.append({
                        'source': source,
                        'content': scraped.get('markdown', ''),
                        'html': scraped.get('html', '')
                    })
            except Exception as e:
                print(f"[错误] 抓取失败: {e}")
        
        return results
    
    def extract_article(self, url: str) -> Dict:
        """
        从 URL 提取文章内容
        
        Args:
            url: 文章 URL
        
        Returns:
            提取的文章内容
        """
        scraped = self.scrape_url(url)
        
        # 提取标题和正文
        markdown = scraped.get('markdown', '')
        
        # 简单解析
        lines = markdown.split('\n')
        title = lines[0] if lines else "未知标题"
        content = '\n'.join(lines[1:]) if len(lines) > 1 else ""
        
        return {
            'title': title,
            'content': content,
            'url': url,
            'timestamp': datetime.now().isoformat()
        }
    
    def generate_article(self, topic: str, source_content: str) -> str:
        """
        使用 AI 生成文章
        
        Args:
            topic: 主题
            source_content: 源内容
        
        Returns:
            生成的文章
        """
        # 这里可以调用 AI API
        # 临时方案：返回简单模板
        
        article = f"""
# {topic}

## 背景

{source_content[:500]}...

## 分析

（AI 生成的分析内容）

## 结论

（AI 生成的结论）

---
来源: Firecrawl 自动抓取
生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M')}
"""
        
        return article
    
    def save_docx(self, title: str, content: str) -> Path:
        """
        保存为 DOCX
        
        Args:
            title: 文章标题
            content: 文章内容
        
        Returns:
            保存的文件路径
        """
        doc = Document()
        doc.add_heading(title, level=0)
        
        # 添加内容段落
        for line in content.split('\n'):
            if line.strip():
                doc.add_paragraph(line)
        
        # 保存
        filename = f"{title[:30]}_{datetime.now().strftime('%H%M')}.docx"
        filepath = self.output_dir / filename
        
        doc.save(filepath)
        print(f"[保存] {filepath}")
        
        return filepath
    
    def run(self) -> Dict:
        """
        运行完整流程
        
        Returns:
            运行结果
        """
        print("=" * 60)
        print("🔥 Firecrawl Hotspot News Auto-Writer")
        print("=" * 60)
        
        # 1. 抓取热点
        trends = self.search_trends()
        print(f"[结果] 抓取 {len(trends)} 个来源")
        
        # 2. 提取内容
        if trends:
            first_trend = trends[0]
            content = first_trend.get('content', '')
            
            # 3. 生成文章
            article = self.generate_article("今日热点", content)
            
            # 4. 保存
            filepath = self.save_docx("今日热点", article)
            
            return {
                'title': "今日热点",
                'article': article,
                'filepath': str(filepath),
                'sources': len(trends)
            }
        
        return {
            'error': '未抓取到内容'
        }


def main():
    """主函数"""
    # 需要设置环境变量 FIRECRAWL_API_KEY
    if not os.getenv("FIRECRAWL_API_KEY"):
        print("请设置环境变量: FIRECRAWL_API_KEY")
        print("获取 API Key: https://www.firecrawl.dev/")
        return
    
    writer = HotspotWriter()
    result = writer.run()
    
    print("\n" + "=" * 60)
    print("结果:")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print("=" * 60)


if __name__ == "__main__":
    main()