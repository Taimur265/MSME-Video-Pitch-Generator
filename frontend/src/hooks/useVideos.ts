import { useState, useEffect } from 'react';
import { videoService } from '../services/videos';
import { Video, VideoTemplate } from '../types';
import toast from 'react-hot-toast';

export function useVideos() {
  const [videos, setVideos] = useState<Video[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [total, setTotal] = useState(0);
  const [page, setPage] = useState(1);

  const fetchVideos = async (pageNum: number = 1, status?: string) => {
    setLoading(true);
    setError(null);
    try {
      const response = await videoService.getVideos(pageNum, 10, status);
      setVideos(response.videos);
      setTotal(response.total);
      setPage(response.page);
    } catch (err) {
      setError('Failed to fetch videos');
      toast.error('Failed to fetch videos');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchVideos();
  }, []);

  return { videos, loading, error, total, page, fetchVideos, setPage };
}

export function useVideo(id: number) {
  const [video, setVideo] = useState<Video | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchVideo = async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await videoService.getVideo(id);
      setVideo(data);
    } catch (err) {
      setError('Failed to fetch video');
      toast.error('Failed to fetch video');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (id) fetchVideo();
  }, [id]);

  return { video, loading, error, fetchVideo, setVideo };
}

export function useTemplates() {
  const [templates, setTemplates] = useState<VideoTemplate[]>([]);
  const [loading, setLoading] = useState(false);

  const fetchTemplates = async (industry?: string, style?: string) => {
    setLoading(true);
    try {
      const data = await videoService.getTemplates(industry, style);
      setTemplates(data);
    } catch (err) {
      toast.error('Failed to fetch templates');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchTemplates();
  }, []);

  return { templates, loading, fetchTemplates };
}
