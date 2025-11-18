import api from './api';
import { Video, VideoCreateRequest, ScriptGenerationRequest, ScriptGenerationResponse, VideoTemplate } from '../types';

export const videoService = {
  async createVideo(data: VideoCreateRequest): Promise<Video> {
    const response = await api.post<Video>('/videos', data);
    return response.data;
  },

  async getVideos(page: number = 1, perPage: number = 10, status?: string): Promise<{
    videos: Video[];
    total: number;
    page: number;
    per_page: number;
  }> {
    const params = new URLSearchParams({ page: page.toString(), per_page: perPage.toString() });
    if (status) params.append('status', status);

    const response = await api.get(`/videos?${params}`);
    return response.data;
  },

  async getVideo(id: number): Promise<Video> {
    const response = await api.get<Video>(`/videos/${id}`);
    return response.data;
  },

  async updateVideo(id: number, data: Partial<Video>): Promise<Video> {
    const response = await api.patch<Video>(`/videos/${id}`, data);
    return response.data;
  },

  async deleteVideo(id: number): Promise<void> {
    await api.delete(`/videos/${id}`);
  },

  async uploadPdf(videoId: number, file: File): Promise<{ message: string; extracted_data: Record<string, unknown> }> {
    const formData = new FormData();
    formData.append('file', file);

    const response = await api.post(`/videos/${videoId}/upload-pdf`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
    return response.data;
  },

  async generateScript(videoId: number, data: ScriptGenerationRequest): Promise<ScriptGenerationResponse> {
    const response = await api.post<ScriptGenerationResponse>(`/videos/${videoId}/generate-script`, data);
    return response.data;
  },

  async generateVideo(videoId: number): Promise<{ message: string; video_id: number }> {
    const response = await api.post(`/videos/${videoId}/generate`);
    return response.data;
  },

  async uploadLogo(videoId: number, file: File): Promise<{ message: string }> {
    const formData = new FormData();
    formData.append('file', file);

    const response = await api.post(`/videos/${videoId}/upload-logo`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
    return response.data;
  },

  async uploadReferenceImage(videoId: number, sceneNumber: number, file: File): Promise<{ message: string }> {
    const formData = new FormData();
    formData.append('file', file);

    const response = await api.post(`/videos/${videoId}/upload-reference-image?scene_number=${sceneNumber}`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
    return response.data;
  },

  async getTemplates(industry?: string, style?: string): Promise<VideoTemplate[]> {
    const params = new URLSearchParams();
    if (industry) params.append('industry', industry);
    if (style) params.append('style', style);

    const response = await api.get<VideoTemplate[]>(`/templates?${params}`);
    return response.data;
  },

  async getTemplate(id: number): Promise<VideoTemplate> {
    const response = await api.get<VideoTemplate>(`/templates/${id}`);
    return response.data;
  },
};
