import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useForm } from 'react-hook-form';
import { useDropzone } from 'react-dropzone';
import toast from 'react-hot-toast';
import { videoService } from '../services/videos';
import { VideoCreateRequest, VideoStyle } from '../types';
import {
  DocumentArrowUpIcon,
  SparklesIcon,
  ArrowRightIcon,
} from '@heroicons/react/24/outline';

export default function CreateVideo() {
  const [step, setStep] = useState(1);
  const [loading, setLoading] = useState(false);
  const [videoId, setVideoId] = useState<number | null>(null);
  const [pdfFile, setPdfFile] = useState<File | null>(null);
  const [extractedData, setExtractedData] = useState<Record<string, unknown> | null>(null);
  const [generatedScript, setGeneratedScript] = useState('');
  const navigate = useNavigate();

  const { register, handleSubmit, watch, formState: { errors } } = useForm<VideoCreateRequest>({
    defaultValues: {
      style: 'corporate',
      format: 'landscape',
      duration_seconds: 30,
      script_language: 'en',
    },
  });

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    accept: { 'application/pdf': ['.pdf'] },
    maxFiles: 1,
    onDrop: (files) => {
      if (files[0]) {
        setPdfFile(files[0]);
      }
    },
  });

  const styles: { value: VideoStyle; label: string; description: string }[] = [
    { value: 'corporate', label: 'Corporate', description: 'Professional and confident' },
    { value: 'dynamic', label: 'Dynamic', description: 'Energetic and exciting' },
    { value: 'storytelling', label: 'Storytelling', description: 'Narrative and emotional' },
    { value: 'minimal', label: 'Minimal', description: 'Clean and impactful' },
  ];

  const durations = [
    { value: 30, label: '30 seconds', price: 'PKR 2,000' },
    { value: 60, label: '60 seconds', price: 'PKR 3,500' },
    { value: 120, label: '2 minutes', price: 'PKR 5,000' },
  ];

  const onCreateVideo = async (data: VideoCreateRequest) => {
    setLoading(true);
    try {
      const video = await videoService.createVideo(data);
      setVideoId(video.id);

      if (pdfFile) {
        const result = await videoService.uploadPdf(video.id, pdfFile);
        setExtractedData(result.extracted_data);
      }

      setStep(2);
      toast.success('Video project created!');
    } catch (error: unknown) {
      const err = error as { response?: { data?: { detail?: string } } };
      toast.error(err.response?.data?.detail || 'Failed to create video');
    } finally {
      setLoading(false);
    }
  };

  const onGenerateScript = async () => {
    if (!videoId) return;

    setLoading(true);
    try {
      const result = await videoService.generateScript(videoId, {
        language: watch('script_language'),
        style: watch('style'),
        duration_seconds: watch('duration_seconds'),
      });

      setGeneratedScript(result.script);
      setStep(3);
      toast.success('Script generated!');
    } catch (error: unknown) {
      const err = error as { response?: { data?: { detail?: string } } };
      toast.error(err.response?.data?.detail || 'Failed to generate script');
    } finally {
      setLoading(false);
    }
  };

  const onStartGeneration = async () => {
    if (!videoId) return;

    setLoading(true);
    try {
      // Update script if modified
      if (generatedScript) {
        await videoService.updateVideo(videoId, { script_text: generatedScript });
      }

      await videoService.generateVideo(videoId);
      toast.success('Video generation started!');
      navigate(`/videos/${videoId}`);
    } catch (error: unknown) {
      const err = error as { response?: { data?: { detail?: string } } };
      toast.error(err.response?.data?.detail || 'Failed to start generation');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-3xl mx-auto">
      <h1 className="text-2xl font-bold text-gray-900 mb-6">Create Video Pitch</h1>

      {/* Progress steps */}
      <div className="flex items-center mb-8">
        {[1, 2, 3].map((s) => (
          <div key={s} className="flex items-center">
            <div
              className={`w-8 h-8 rounded-full flex items-center justify-center font-medium ${
                step >= s
                  ? 'bg-primary-600 text-white'
                  : 'bg-gray-200 text-gray-600'
              }`}
            >
              {s}
            </div>
            {s < 3 && (
              <div
                className={`w-24 h-1 mx-2 ${
                  step > s ? 'bg-primary-600' : 'bg-gray-200'
                }`}
              />
            )}
          </div>
        ))}
      </div>

      {/* Step 1: Basic Info & Upload */}
      {step === 1 && (
        <form onSubmit={handleSubmit(onCreateVideo)} className="space-y-6">
          <div className="card">
            <h2 className="text-lg font-semibold mb-4">Video Details</h2>

            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700">Title *</label>
                <input
                  type="text"
                  {...register('title', { required: 'Title is required' })}
                  className="input mt-1"
                  placeholder="My Business Pitch"
                />
                {errors.title && (
                  <p className="mt-1 text-sm text-red-600">{errors.title.message}</p>
                )}
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700">Description</label>
                <textarea
                  {...register('description')}
                  className="input mt-1"
                  rows={3}
                  placeholder="Brief description of your video pitch"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Style</label>
                <div className="grid grid-cols-2 gap-3">
                  {styles.map((style) => (
                    <label
                      key={style.value}
                      className={`card cursor-pointer border-2 transition-colors ${
                        watch('style') === style.value
                          ? 'border-primary-500 bg-primary-50'
                          : 'border-gray-200 hover:border-gray-300'
                      }`}
                    >
                      <input
                        type="radio"
                        {...register('style')}
                        value={style.value}
                        className="hidden"
                      />
                      <p className="font-medium">{style.label}</p>
                      <p className="text-sm text-gray-500">{style.description}</p>
                    </label>
                  ))}
                </div>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">Duration</label>
                <div className="grid grid-cols-3 gap-3">
                  {durations.map((dur) => (
                    <label
                      key={dur.value}
                      className={`card cursor-pointer border-2 text-center transition-colors ${
                        watch('duration_seconds') === dur.value
                          ? 'border-primary-500 bg-primary-50'
                          : 'border-gray-200 hover:border-gray-300'
                      }`}
                    >
                      <input
                        type="radio"
                        {...register('duration_seconds', { valueAsNumber: true })}
                        value={dur.value}
                        className="hidden"
                      />
                      <p className="font-medium">{dur.label}</p>
                      <p className="text-sm text-gray-500">{dur.price}</p>
                    </label>
                  ))}
                </div>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700">Language</label>
                <select {...register('script_language')} className="input mt-1">
                  <option value="en">English</option>
                  <option value="ur">Urdu (Roman)</option>
                </select>
              </div>
            </div>
          </div>

          <div className="card">
            <h2 className="text-lg font-semibold mb-4">Upload Business Document</h2>
            <div
              {...getRootProps()}
              className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-colors ${
                isDragActive
                  ? 'border-primary-500 bg-primary-50'
                  : 'border-gray-300 hover:border-gray-400'
              }`}
            >
              <input {...getInputProps()} />
              <DocumentArrowUpIcon className="h-12 w-12 text-gray-400 mx-auto mb-4" />
              {pdfFile ? (
                <p className="text-primary-600 font-medium">{pdfFile.name}</p>
              ) : (
                <>
                  <p className="text-gray-600">
                    Drag & drop your feasibility report or business plan
                  </p>
                  <p className="text-sm text-gray-500 mt-1">PDF files only, max 50MB</p>
                </>
              )}
            </div>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full btn-primary py-3 flex items-center justify-center space-x-2"
          >
            {loading ? (
              <span>Creating...</span>
            ) : (
              <>
                <span>Continue</span>
                <ArrowRightIcon className="h-5 w-5" />
              </>
            )}
          </button>
        </form>
      )}

      {/* Step 2: Generate Script */}
      {step === 2 && (
        <div className="space-y-6">
          <div className="card">
            <h2 className="text-lg font-semibold mb-4">Extracted Information</h2>
            {extractedData ? (
              <div className="space-y-2 text-sm">
                {Object.entries(extractedData).map(([key, value]) => (
                  value && typeof value === 'string' && (
                    <div key={key}>
                      <span className="font-medium capitalize">{key.replace(/_/g, ' ')}: </span>
                      <span className="text-gray-600">{value}</span>
                    </div>
                  )
                ))}
              </div>
            ) : (
              <p className="text-gray-500">No document uploaded. Script will be generated from default template.</p>
            )}
          </div>

          <button
            onClick={onGenerateScript}
            disabled={loading}
            className="w-full btn-primary py-3 flex items-center justify-center space-x-2"
          >
            {loading ? (
              <span>Generating script...</span>
            ) : (
              <>
                <SparklesIcon className="h-5 w-5" />
                <span>Generate Script with AI</span>
              </>
            )}
          </button>
        </div>
      )}

      {/* Step 3: Review & Generate */}
      {step === 3 && (
        <div className="space-y-6">
          <div className="card">
            <h2 className="text-lg font-semibold mb-4">Review Script</h2>
            <textarea
              value={generatedScript}
              onChange={(e) => setGeneratedScript(e.target.value)}
              className="input font-mono text-sm"
              rows={12}
            />
            <p className="text-sm text-gray-500 mt-2">
              Edit the script as needed before generating the video.
            </p>
          </div>

          <button
            onClick={onStartGeneration}
            disabled={loading}
            className="w-full btn-primary py-3 flex items-center justify-center space-x-2"
          >
            {loading ? (
              <span>Starting generation...</span>
            ) : (
              <>
                <SparklesIcon className="h-5 w-5" />
                <span>Generate Video</span>
              </>
            )}
          </button>
        </div>
      )}
    </div>
  );
}
