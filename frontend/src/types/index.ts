export interface User {
  id: number;
  email: string;
  full_name: string;
  business_name?: string;
  ntn_number?: string;
  business_type?: string;
  location?: string;
  phone?: string;
  is_active: boolean;
  is_verified: boolean;
  video_credits: number;
  created_at: string;
}

export interface Video {
  id: number;
  title: string;
  description?: string;
  source_pdf_url?: string;
  script_text?: string;
  script_language: string;
  style: VideoStyle;
  format: VideoFormat;
  duration_seconds: number;
  logo_url?: string;
  primary_color?: string;
  secondary_color?: string;
  video_url?: string;
  thumbnail_url?: string;
  status: VideoStatus;
  error_message?: string;
  cost_pkr?: number;
  created_at: string;
  completed_at?: string;
  scenes: VideoScene[];
}

export interface VideoScene {
  id: number;
  scene_number: number;
  duration_seconds: number;
  narration_text?: string;
  visual_prompt?: string;
  reference_image_url?: string;
  status: VideoStatus;
}

export interface VideoTemplate {
  id: number;
  name: string;
  description?: string;
  industry?: string;
  style: VideoStyle;
  default_duration: number;
  preview_image_url?: string;
  preview_video_url?: string;
  is_premium: boolean;
}

export type VideoStatus = 'draft' | 'processing' | 'generating' | 'completed' | 'failed';
export type VideoStyle = 'corporate' | 'dynamic' | 'storytelling' | 'minimal';
export type VideoFormat = 'landscape' | 'portrait' | 'square';

export interface VideoCreateRequest {
  title: string;
  description?: string;
  style?: VideoStyle;
  format?: VideoFormat;
  duration_seconds?: number;
  template_id?: number;
  script_language?: string;
  primary_color?: string;
  secondary_color?: string;
}

export interface ScriptGenerationRequest {
  business_summary?: string;
  pdf_content?: string;
  language?: string;
  style?: string;
  duration_seconds?: number;
  industry?: string;
}

export interface ScriptGenerationResponse {
  script: string;
  scenes: Array<{
    scene_number: number;
    duration_seconds: number;
    narration: string;
    visual_prompt: string;
  }>;
  extracted_data: {
    business_name?: string;
    key_message?: string;
    call_to_action?: string;
  };
}

export interface AuthTokens {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

export interface LoginRequest {
  email: string;
  password: string;
}

export interface RegisterRequest {
  email: string;
  password: string;
  full_name: string;
  business_name?: string;
  ntn_number?: string;
  business_type?: string;
  location?: string;
  phone?: string;
}
